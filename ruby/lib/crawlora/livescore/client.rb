require "json"
require "net/http"
require "uri"

module Crawlora
  module Livescore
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
      {"livescore-competition": {"bodyParam": null, "bodyRequired": false, "id": "livescore-competition", "method": "GET", "params": [{"description": "Three to five lowercase path segments following /en/, such as football/england/premier-league or football/england/premier-league/standings", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "football/england/premier-league"}], "path": "/livescore/competition", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-competitions": {"bodyParam": null, "bodyRequired": false, "id": "livescore-competitions", "method": "GET", "params": [], "path": "/livescore/competitions", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "livescore-live-scores": {"bodyParam": null, "bodyRequired": false, "id": "livescore-live-scores", "method": "GET", "params": [{"description": "LiveScore sport id", "enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "soccer"}, {"description": "UTC offset in hours from -12 through 14; defaults to 0", "in": "query", "maximum": 14, "minimum": -12, "name": "timezone_offset", "type": "integer"}, {"description": "Request a paged live feed; defaults to false", "in": "query", "name": "paging", "type": "boolean"}, {"description": "Section Id from the prior paged response, e.g. s-26031", "in": "query", "name": "cursor", "type": "string", "x-example": "s-26031"}, {"description": "Page direction in paged mode", "enum": ["down", "up"], "in": "query", "name": "direction", "type": "string"}], "path": "/livescore/live-scores", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"in": "query", "name": "timezone_offset", "type": "integer"}, {"in": "query", "name": "paging", "type": "boolean"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["down", "up"], "in": "query", "name": "direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-match": {"bodyParam": null, "bodyRequired": false, "id": "livescore-match", "method": "GET", "params": [{"description": "Five path segments following /en/ in a LiveScore match URL", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "football/uefa-nations-league/league-b-group-3/austria-vs-israel/1738267"}], "path": "/livescore/match", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-match-stats": {"bodyParam": null, "bodyRequired": false, "id": "livescore-match-stats", "method": "GET", "params": [{"description": "Five-segment path after /en/ from a LiveScore match URL", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "football/uefa-nations-league/league-b-group-3/austria-vs-israel/1738267"}], "path": "/livescore/match-stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-news": {"bodyParam": null, "bodyRequired": false, "id": "livescore-news", "method": "GET", "params": [{"description": "all or a lowercase path from /livescore/news-categories; up to six segments", "in": "query", "name": "category", "required": true, "type": "string", "x-example": "football/premier-league"}], "path": "/livescore/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "category", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-news-article": {"bodyParam": null, "bodyRequired": false, "id": "livescore-news-article", "method": "GET", "params": [{"description": "Two to eight lowercase path segments after /en/news/, copied from an article slug", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "football/man-city-guilty-of-114-charges-what-happens-next-man-city-square"}], "path": "/livescore/news-article", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-news-categories": {"bodyParam": null, "bodyRequired": false, "id": "livescore-news-categories", "method": "GET", "params": [], "path": "/livescore/news-categories", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "livescore-news-feed": {"bodyParam": null, "bodyRequired": false, "id": "livescore-news-feed", "method": "GET", "params": [{"default": false, "description": "Include full RSS article content when available", "in": "query", "name": "include_content", "type": "boolean"}], "path": "/livescore/news-feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "include_content", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "livescore-news-publishers": {"bodyParam": null, "bodyRequired": false, "id": "livescore-news-publishers", "method": "GET", "params": [], "path": "/livescore/news-publishers", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "livescore-player": {"bodyParam": null, "bodyRequired": false, "id": "livescore-player", "method": "GET", "params": [{"description": "season-stats/player-slug/numeric-player-id path copied from a public LiveScore player link", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "season-stats/radek-vitek/56253"}], "path": "/livescore/player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-scores": {"bodyParam": null, "bodyRequired": false, "id": "livescore-scores", "method": "GET", "params": [{"description": "LiveScore sport id", "enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "soccer"}, {"description": "Calendar date in YYYYMMDD format", "in": "query", "name": "date", "required": true, "type": "string", "x-example": "20260926"}, {"description": "UTC offset in hours from -12 through 14; defaults to 0", "in": "query", "maximum": 14, "minimum": -12, "name": "timezone_offset", "type": "integer"}, {"description": "Request one UI-style page; defaults to false (full-day feed)", "in": "query", "name": "paging", "type": "boolean"}, {"description": "Section Id from the prior paged response, e.g. s-26031", "in": "query", "name": "cursor", "type": "string", "x-example": "s-26031"}, {"description": "Page direction in paged mode", "enum": ["down", "up"], "in": "query", "name": "direction", "type": "string"}], "path": "/livescore/scores", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"in": "query", "name": "date", "required": true, "type": "string"}, {"in": "query", "name": "timezone_offset", "type": "integer"}, {"in": "query", "name": "paging", "type": "boolean"}, {"in": "query", "name": "cursor", "type": "string"}, {"enum": ["down", "up"], "in": "query", "name": "direction", "type": "string"}], "security": ["ApiKeyAuth"]}, "livescore-scores-toc": {"bodyParam": null, "bodyRequired": false, "id": "livescore-scores-toc", "method": "GET", "params": [{"description": "LiveScore sport id", "enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "soccer"}, {"description": "Calendar date in YYYYMMDD format", "in": "query", "name": "date", "required": true, "type": "string", "x-example": "20260926"}, {"description": "UTC offset in hours from -12 through 14; defaults to 0", "in": "query", "maximum": 14, "minimum": -12, "name": "timezone_offset", "type": "integer"}], "path": "/livescore/scores-toc", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"in": "query", "name": "date", "required": true, "type": "string"}, {"in": "query", "name": "timezone_offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "livescore-search": {"bodyParam": null, "bodyRequired": false, "id": "livescore-search", "method": "GET", "params": [{"description": "LiveScore sport token", "enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string", "x-example": "soccer"}, {"description": "Optional free-text team, competition, or region term (up to 100 characters). Omit or leave empty to browse current results.", "in": "query", "maxLength": 100, "name": "query", "type": "string", "x-example": "Manchester City"}, {"description": "Optional results per section (1 to 100). Defaults to 10 for a text query or 50 when query is empty.", "in": "query", "maximum": 100, "minimum": 1, "name": "limit", "type": "integer", "x-example": 50}], "path": "/livescore/search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["soccer", "hockey", "basketball", "tennis", "cricket"], "in": "query", "name": "sport", "required": true, "type": "string"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "limit", "type": "integer"}], "security": ["ApiKeyAuth"]}, "livescore-sports": {"bodyParam": null, "bodyRequired": false, "id": "livescore-sports", "method": "GET", "params": [], "path": "/livescore/sports", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "livescore-team": {"bodyParam": null, "bodyRequired": false, "id": "livescore-team", "method": "GET", "params": [{"description": "Five to nine lowercase path segments following /en/ from a public LiveScore team page or linked tab", "in": "query", "name": "path", "required": true, "type": "string", "x-example": "football/team/name/2909/stats/teams/70"}], "path": "/livescore/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "path", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["livescore-competition", "livescore-competitions", "livescore-live-scores", "livescore-match", "livescore-match-stats", "livescore-news", "livescore-news-article", "livescore-news-categories", "livescore-news-feed", "livescore-news-publishers", "livescore-player", "livescore-scores", "livescore-scores-toc", "livescore-search", "livescore-sports", "livescore-team"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-livescore-ruby/0.1.0", transport: nil)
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

            define_method('competition') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-competition', params, response_type: response_type)
      end
      define_method('competitions') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-competitions', params, response_type: response_type)
      end
      define_method('live_scores') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-live-scores', params, response_type: response_type)
      end
      define_method('match') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-match', params, response_type: response_type)
      end
      define_method('match_stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-match-stats', params, response_type: response_type)
      end
      define_method('news') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-news', params, response_type: response_type)
      end
      define_method('news_article') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-news-article', params, response_type: response_type)
      end
      define_method('news_categories') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-news-categories', params, response_type: response_type)
      end
      define_method('news_feed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-news-feed', params, response_type: response_type)
      end
      define_method('news_publishers') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-news-publishers', params, response_type: response_type)
      end
      define_method('player') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-player', params, response_type: response_type)
      end
      define_method('scores') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-scores', params, response_type: response_type)
      end
      define_method('scores_toc') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-scores-toc', params, response_type: response_type)
      end
      define_method('search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-search', params, response_type: response_type)
      end
      define_method('sports') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-sports', params, response_type: response_type)
      end
      define_method('team') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('livescore-team', params, response_type: response_type)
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
