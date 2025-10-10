require 'open-uri'
require 'json'

# Parsing
def download_json_perks_images(json_path, images_path)
    perks_json = File.open(json_path) { |file| file.read()}
    perks_hash = JSON.parse(perks_json)

    perks_hash.each do |perk|
        image = URI.open(perk['image_url'])

        File.open("#{images_path}/#{perk['name']}.png", 'w') { |file| file.write(image.read)}
    end
end

download_json_perks_images('json/survivor_perks.json', 'images/survivor-perks')
download_json_perks_images('json/killer-perks.json',   'images/killer-perks')
