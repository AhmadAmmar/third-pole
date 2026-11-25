"""One-off rewrite of slide titles and figurative sentences into descriptive, self-contained wording (all posts).
Record of what changed and why: docs/lessons.md, "Scientific, self-contained wording". Each deck's CHANGES.md also
records the diff on its next build.

    python build/style_rewrite_2026_11_25.py
"""
from pathlib import Path

POSTS = Path(__file__).resolve().parents[1] / "web/brand/azadi/posts"
T = {
 "2026-11-air": {"Smog has no border": "Winter smog across both Punjabs", "One haze over two Punjabs": "The same smog over Indian and Pakistani Punjab",
                 "How a groundwater law moved the smoke": "A 2009 groundwater law and the timing of crop burning",
                 "One airshed needs one plan": "A joint plan for a shared airshed"},
 "2026-12-air-map": {"One region, one air": "Fine-particle pollution across South Asia", "Years of life lost": "Years of life lost to fine particles",
                     "The hotspots are power plants": "Nitrogen dioxide hotspots at power plants", "Sulphur from coal": "Sulphur dioxide from coal plants",
                     "Asthma from traffic and power": "Asthma linked to nitrogen dioxide", "Dust from the dry west": "Dust from the western deserts",
                     "Where nobody measures": "Districts without air-quality monitors"},
 "2026-12-astore": {"A road below Nanga Parbat": "The Astore road below Nanga Parbat", "Low beside the river": "Stretches low beside the river",
                    "Under the cliffs": "Rockfall below steep slopes"},
 "2026-12-bangladesh": {"Land and water, moving": "River, coast and land change in Bangladesh", "Land taken by the river": "Land eroded by the Padma, 1990–2025",
                        "The braided Jamuna": "Erosion and new chars on the Jamuna", "Coal at the forest's edge": "The Rampal coal plant beside the Sundarbans",
                        "Hills cleared for camps": "Forest cleared for the Rohingya camps", "The sea comes inland": "Flooding after Cyclone Remal, May 2024"},
 "2026-12-cop31": {"The mountains left off the agenda": "COP31 and the Third Pole", "A seat at the table": "The request for a mountains agenda item",
                   "What 3 °C means here": "Glacial lake floods in a warmer climate", "Losses already paid": "Pakistan's 2022 flood losses and loans",
                   "Markets, not money": "What COP31 agreed: carbon market rules", "Who came to Antalya": "Fossil fuel groups at COP31",
                   "Net zero, offsets, capture": "Limits of net zero, offsets and carbon capture",
                   "Clean power, flooded valleys": "Hydropower and carbon credits in the mountains",
                   "The same economy": "Global and local causes of change", "A South Asian answer": "Proposals beyond the COP"},
 "2026-12-cryosphere": {"Where the ice is changing": "Where snow and ice are changing", "The snow holds, the warmth grows": "Steady snow cover, warming summers",
                        "Is the Karakoram different?": "The Karakoram's slower glacier loss", "Lakes where ice used to be": "Glacial lakes, 2008 and 2017",
                        "When a lake bursts": "Recorded glacial lake outburst floods", "The frozen plateau": "Where the ground stays frozen (permafrost)",
                        "Watching the lakes, warning the valleys": "Lake monitoring and early warning"},
 "2026-12-dhaka": {"Dhaka between four rivers": "Dhaka and its four rivers", "One of the densest cities": "Population density in Dhaka",
                   "The wetlands that were filled": "Wetlands filled since 1990", "Filling the east": "Land filling in east Dhaka",
                   "Rivers that carry the city's waste": "Waste discharged into Dhaka's rivers", "After the rain": "Waterlogging after heavy rain",
                   "The air of the brick fields": "Brick kilns and air pollution", "Bangladesh's dirtiest air": "Where Bangladesh's air is most polluted",
                   "Dry-season air, monsoon air": "Air pollution by season", "The delta's groundwater": "Groundwater change under the delta"},
 "2026-12-groundwater": {"The water we cannot see": "Groundwater measured from space", "Falling under the plains": "Groundwater falling under the plains",
                         "Cubic kilometres a year": "Groundwater loss by region, km³ a year", "Slower in India, faster again in Pakistan": "Loss rates by period, India and Pakistan",
                         "Melting ice, counted apart": "Separating glacier melt from groundwater", "When pumping makes the ground sink": "Land subsidence from pumping",
                         "Recharge more, pump less": "Proposals: recharge and pumping limits"},
 "2026-12-indus-dams": {"Three dams, one river": "Tarbela, Neelum-Jhelum and Diamer-Bhasha", "What the database misses": "Upper Indus dams missing from Global Dam Watch",
                        "The dam held, the tunnel did not": "Tarbela T-5 tunnel collapse, November 2026", "A river turned off and on": "Neelum River water area, plant running and shut",
                        "The costliest plant, shut": "Neelum-Jhelum plant shut since 2024", "Eighty kilometres of valley": "Modelled Diamer-Bhasha reservoir",
                        "What the water will cover": "Homes, road and rock art in the reservoir"},
 "2026-12-karachi": {"Karachi's problems are connected": "Karachi's water, flood, heat and land problems", "Water in, waste out": "Water supply and sewage flows",
                     "Where water stands": "Where floodwater stands", "Cooler by day, hotter by night": "Daytime and night-time heat",
                     "The water underground": "Groundwater use in Karachi", "Checking the radar": "Testing the radar measurements",
                     "Where the sea will reach": "Land below future high tides", "Transit for one in eight": "Population near rapid transit",
                     "Fix the pipes before adding water": "Proposal: repair pipes before new supply",
                     "Collect the waste, keep the drains open, protect the coast": "Proposals: waste, drains and coast",
                     "Shade the city, stop overpumping, move people": "Proposals: heat, groundwater and relocation"},
 "2026-12-karachi-commons": {"Who the sea wall is for": "Who a sea wall would protect", "What a market calculation protects": "A cost-benefit view of coastal defence",
                             "Land taken from the sea": "Land reclaimed from the sea, 1991–2023", "Why that answer is wrong": "Limits of the cost-benefit view",
                             "Give the mangroves to the people who live from them": "Proposal: community mangrove management",
                             "Plots without people": "Empty plots in speculative housing schemes", "Towns on a railway": "Proposed towns along a railway",
                             "How the proposal is set": "Parameters of the proposal", "Rebuild where it is safe, together": "Proposal: relocation from high-risk areas",
                             "Water, shade and transport for everyone": "Proposal: shared water, shade and transport",
                             "Sprawl would cover the hills": "Land needed if sprawl continues", "The water exists; the pipes decide who gets it": "Water supply against distribution",
                             "How we chose where to build": "Siting criteria", "What the numbers prove, and what they do not": "Limits of this analysis"},
 "2026-12-karachi-plan": {"Rails, stations and homes": "A rail and housing plan for Karachi", "Mid-rise, not towers": "Building heights in the plan"},
 "2026-12-karachi-rivers": {"A city sorted by two rivers": "Karachi's Lyari and Malir river basins", "Upstream and downstream": "Upstream and downstream districts",
                            "The streams we built over": "Streams built over by the city", "Reading the old streams today": "Old streams and today's nullahs",
                            "Water flows in from the edges, waste flows down to the poor": "Water sources and waste destinations by district",
                            "Industry on the banks, wealth on the coast": "Industry along the rivers, wealthy areas on the coast"},
 "2026-12-military-land": {"The military's land": "Land controlled by Pakistan's armed forces", "An eighth of state land": "11.58 million acres: how the land is held",
                           "Where the land went": "Land allotted to military personnel, by district", "Land for loyalty": "Colonial land-grant laws and grants by rank",
                           "Ownership or death": "The Okara military farms and the tenants", "The visible 1.3%": "Military land on OpenStreetMap: 1.3% of the total",
                           "Corporate farms and canals": "Corporate farming leases and the Cholistan canals"},
 "2026-12-orange-line": {"Twenty-six stations": "Lahore's Orange Line in Lahore in Motion", "Twenty-seven kilometres": "The 27 km route and its 26 stations",
                         "One station, one story": "The book's chapters: stations 1 to 13", "Down Multan Road": "The book's chapters: stations 14 to 26",
                         "A viaduct by the garden": "The viaduct beside Shalamar Bagh", "Homes on the route": "Demolitions near UET",
                         "Cut in two": "Demolitions at Lakshmi Chowk", "A shrine above the tunnel": "The underground section at Anarkali",
                         "The gate of four towers": "The line around Chauburji"},
 "2026-12-subsidence": {"The ground is sinking": "Land subsidence in Karachi and Lahore", "Named places, measured": "Subsidence rates at named places",
                        "Testing every pixel": "Reliability test of the radar data", "A bowl under Lahore": "The subsiding area under Lahore",
                        "Stop the pumping, slow the sinking": "Proposals: reduce pumping, recharge"},
 "2026-12-thirdpole-ecology": {"A mountain system under strain": "Ecological and social problems of the Third Pole", "Reading the mountains": "Glossary",
                              "Less snow, sooner gone": "Change in snow-cover days, 2001–2025", "Same question, different answer": "Our check of ICIMOD's 2026 snow figure",
                              "Lakes behind loose dams": "Glacial lakes, 2008 and 2017", "A boom in dams": "Dams built since 2000",
                              "Aquifers pumped dry": "Groundwater loss under the plains", "Smog against the mountains": "Winter air pollution below the Himalaya",
                              "Habitat between dams": "Snow leopard records and dams", "Built to fail": "Hazards along the Astore road",
                              "Who pays, who resists": "Disasters, struggles and projects, 1984–2026", "Soldiers and scientists": "Military and research sites on open maps",
                              "Whose emissions, whose extraction": "Which causes the evidence supports", "An eco-socialist programme": "Proposals: water, land and rivers",
                              "A South Asian solidarity": "Proposals: finance and regional cooperation"},
}
B = {
 "2026-12-bangladesh": {"and its land and water are moving faster than almost anywhere.": "and its riverbanks and coast change every year."},
 "2026-12-orange-line": {"2 Islam Bagh: new landmarks for finding the way.": "2 Islam Bagh: the stations as new landmarks.",
                         "3 Salamatpura: a place on GT Road even Lahoris cannot place.": "3 Salamatpura: a little-known neighbourhood on GT Road.",
                         "4 Mehmood Booti: workers' commute.": "4 Mehmood Booti: workers commuting to factories near Thokar.",
                         "10 Lahore Railway: a city built in layers.": "10 Lahore Railway: buildings from successive eras.",
                         "15 Gulshan-e-Ravi: the middle class on show.": "15 Gulshan-e-Ravi: how the middle class presents itself.",
                         "16 Samanabad: two Lahores joined.": "16 Samanabad: travel between the old city and the new suburbs.",
                         "17 Bund Road: a city torn up for the line.": "17 Bund Road: demolition for the line.",
                         "26 Ali Town: the terminus.": "26 Ali Town: the southern terminus."},
}


def main():
    for post, m in T.items():
        p = POSTS / post / "slides.tex"; s = p.read_text(encoding="utf-8"); n = 0
        for a, b in m.items():
            key = "\\title{" + a + "}"
            if key in s:
                s = s.replace(key, "\\title{" + b + "}"); n += 1
            else:
                print("  not found:", post, a)
        for a, b in B.get(post, {}).items():
            if a in s:
                s = s.replace(a, b); n += 1
            else:
                print("  not found:", post, a[:50])
        p.write_text(s, encoding="utf-8"); print(post, n, "changes")


if __name__ == "__main__":
    main()
