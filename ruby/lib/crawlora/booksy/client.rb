require "json"
require "net/http"
require "uri"

module Crawlora
  module Booksy
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"booksy-business": {"bodyParam": null, "bodyRequired": false, "id": "booksy-business", "method": "GET", "params": [{"description": "Numeric Booksy business id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 481342}, {"description": "Market host", "enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string", "x-example": "us"}], "path": "/booksy/business", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "booksy-business-review-photos": {"bodyParam": null, "bodyRequired": false, "id": "booksy-business-review-photos", "method": "GET", "params": [{"description": "Numeric Booksy business id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 481342}, {"description": "Market host", "enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "1-based page, default 1, maximum 1000", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Photos per page, default 20, maximum 100", "in": "query", "name": "page_size", "type": "integer", "x-example": 20}], "path": "/booksy/business-review-photos", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}], "security": ["ApiKeyAuth"]}, "booksy-business-reviews": {"bodyParam": null, "bodyRequired": false, "id": "booksy-business-reviews", "method": "GET", "params": [{"description": "Numeric Booksy business id", "in": "query", "name": "id", "required": true, "type": "integer", "x-example": 481342}, {"description": "Market host", "enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "1-based page, default 1, maximum 1000", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Reviews per page, default 20, maximum 100", "in": "query", "name": "page_size", "type": "integer", "x-example": 20}, {"description": "Review order; newest is the default", "enum": ["newest", "oldest", "highest_rated", "lowest_rated"], "in": "query", "name": "sort", "type": "string", "x-example": "newest"}, {"description": "Star ratings to keep, comma-separated values 1 to 5", "in": "query", "name": "rating", "type": "string", "x-example": "1,2"}, {"description": "Staff ids from reviews[].staff[].id, comma-separated, at most 50", "in": "query", "name": "staffer_ids", "type": "string", "x-example": "1360048"}], "path": "/booksy/business-reviews", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "id", "required": true, "type": "integer"}, {"enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"enum": ["newest", "oldest", "highest_rated", "lowest_rated"], "in": "query", "name": "sort", "type": "string"}, {"in": "query", "name": "rating", "type": "string"}, {"in": "query", "name": "staffer_ids", "type": "string"}], "security": ["ApiKeyAuth"]}, "booksy-businesses": {"bodyParam": null, "bodyRequired": false, "id": "booksy-businesses", "method": "GET", "params": [{"description": "Market host", "enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string", "x-example": "us"}, {"description": "1-based page number, default 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Records per page, default 20, maximum 100", "in": "query", "name": "page_size", "type": "integer", "x-example": 20}, {"description": "Top-level category id from booksy-categories (integer, not a slug)", "in": "query", "name": "category", "type": "integer", "x-example": 6}, {"description": "Treatment id from booksy-treatment-hints (integer, not a slug)", "in": "query", "name": "treatment", "type": "integer", "x-example": 363}, {"description": "Free-text search term; at least one of category, treatment or query is required", "in": "query", "name": "query", "type": "string", "x-example": "braids"}, {"description": "Booksy location id, e.g. 30067 for New York City", "in": "query", "name": "location_id", "type": "integer", "x-example": 30067}, {"description": "Location name for the server to resolve, e.g. New York City", "in": "query", "name": "location_name", "type": "string", "x-example": "New York City"}, {"description": "Listing order; distance needs a location, score is the default ranking, by_ids requires business_ids", "enum": ["distance", "score", "top_rated", "by_ids"], "in": "query", "name": "sort_order", "type": "string", "x-example": "distance"}, {"description": "Ranking personalisation for a stated client gender; reorders but does not filter", "enum": ["M", "F", "R"], "in": "query", "name": "gender", "type": "string", "x-example": "F"}, {"description": "Only businesses open now", "in": "query", "name": "open_now", "type": "boolean", "x-example": true}, {"description": "Only businesses running a special offer", "in": "query", "name": "has_special_offers", "type": "boolean", "x-example": true}, {"description": "Only businesses with online services", "in": "query", "name": "has_online_services", "type": "boolean", "x-example": true}, {"description": "Only businesses that accept Booksy Pay", "in": "query", "name": "accept_booksy_pay", "type": "boolean", "x-example": true}, {"description": "Only businesses that accept Booksy gift cards", "in": "query", "name": "accept_booksy_gift_cards", "type": "boolean", "x-example": true}, {"description": "Only businesses with traveling (mobile) services", "in": "query", "name": "has_traveling_services", "type": "boolean", "x-example": true}, {"description": "Comma-separated business ids for a bulk lookup, at most 100; required with sort_order=by_ids", "in": "query", "name": "business_ids", "type": "string", "x-example": "421547,646877"}], "path": "/booksy/businesses", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "category", "type": "integer"}, {"in": "query", "name": "treatment", "type": "integer"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "location_id", "type": "integer"}, {"in": "query", "name": "location_name", "type": "string"}, {"enum": ["distance", "score", "top_rated", "by_ids"], "in": "query", "name": "sort_order", "type": "string"}, {"enum": ["M", "F", "R"], "in": "query", "name": "gender", "type": "string"}, {"in": "query", "name": "open_now", "type": "boolean"}, {"in": "query", "name": "has_special_offers", "type": "boolean"}, {"in": "query", "name": "has_online_services", "type": "boolean"}, {"in": "query", "name": "accept_booksy_pay", "type": "boolean"}, {"in": "query", "name": "accept_booksy_gift_cards", "type": "boolean"}, {"in": "query", "name": "has_traveling_services", "type": "boolean"}, {"in": "query", "name": "business_ids", "type": "string"}], "security": ["ApiKeyAuth"]}, "booksy-categories": {"bodyParam": null, "bodyRequired": false, "id": "booksy-categories", "method": "GET", "params": [{"description": "Market host", "enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string", "x-example": "us"}], "path": "/booksy/categories", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "booksy-treatment-hints": {"bodyParam": null, "bodyRequired": false, "id": "booksy-treatment-hints", "method": "GET", "params": [{"description": "Search text that seeds the hint lookup", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "haircut"}, {"description": "Market host", "enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string", "x-example": "us"}], "path": "/booksy/treatment-hints", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}, "booksy-treatments": {"bodyParam": null, "bodyRequired": false, "id": "booksy-treatments", "method": "GET", "params": [{"description": "Top-level category id from booksy-categories (integer, not a slug)", "in": "query", "name": "category", "type": "integer", "x-example": 6}, {"description": "Treatments to return, 1 to 40; defaults to 40, the upstream cap", "in": "query", "name": "limit", "type": "integer", "x-example": 40}, {"description": "Market host", "enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string", "x-example": "us"}], "path": "/booksy/treatments", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "type": "integer"}, {"in": "query", "name": "limit", "type": "integer"}, {"enum": ["ar", "au", "br", "ca", "cl", "co", "de", "es", "fr", "gb", "ie", "it", "mx", "nl", "pl", "pt", "us", "za"], "in": "query", "name": "country", "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["booksy-business", "booksy-business-review-photos", "booksy-business-reviews", "booksy-businesses", "booksy-categories", "booksy-treatment-hints", "booksy-treatments"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-booksy-ruby/0.3.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('business') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('booksy-business', params, response_type: response_type)
      end
      define_method('business_review_photos') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('booksy-business-review-photos', params, response_type: response_type)
      end
      define_method('business_reviews') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('booksy-business-reviews', params, response_type: response_type)
      end
      define_method('businesses') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('booksy-businesses', params, response_type: response_type)
      end
      define_method('categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('booksy-categories', params, response_type: response_type)
      end
      define_method('treatment_hints') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('booksy-treatment-hints', params, response_type: response_type)
      end
      define_method('treatments') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('booksy-treatments', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
