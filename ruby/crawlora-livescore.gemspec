require_relative "lib/crawlora/livescore/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-livescore"
  spec.version = Crawlora::Livescore::VERSION
  spec.summary = "LiveScore API client for Crawlora (16 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted LiveScore API. Access live and dated scores, match statistics, competitions, teams, players, search, and news. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=livescore-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-livescore", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-livescore/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
