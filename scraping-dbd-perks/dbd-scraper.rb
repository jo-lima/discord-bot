require 'mechanize'
require 'json'

# Agent
agent = Mechanize.new
agent.get 'https://deadbydaylight.fandom.com/wiki/Perks#All_Perks'

# Parsing
def parse_perks_table(table_element)
    perks = []

    table_element.css('tr')[1..].each do |row|
        url, name, character = row.css('th')
        description = row.css('td')

        data = {
            image_url:   url.at_css('a')['href'],
            name:        name.text.strip,
            character:   character.text.strip != '.All' ? character.text.strip : 'All',
            description: description.text.strip
        }

        perks << data
    end

    perks
end

# Survivor
survivor_perks =parse_perks_table(agent.page.parser.at_css('a[title*="Ace in the Hole"]').ancestors("table.wikitable").at_css('tbody'))

File.open('json/survivor_perks.json', 'w') { |file| file.write(survivor_perks.to_json)}

# Killer
killer_perks = parse_perks_table(agent.page.parser.at_css('a[title*="A Nurse\'s Calling"]').ancestors("table.wikitable").at_css('tbody'))

File.open('json/killer-perks.json', 'w') { |file| file.write(killer_perks.to_json)}
