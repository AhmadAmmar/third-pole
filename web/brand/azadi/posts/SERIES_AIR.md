# azadi.asia: the air of South Asia, a series of eight posts

One argument per post, 9 to 12 slides each. Instagram allows 20 slides, but completion falls after about 10, and a
series keeps people returning. Together the eight build one case: the air of South Asia is shared, its causes are
political and economic rather than natural, and its costs fall hardest on those who did least to cause them. Each post
names places on both sides of borders, explains its data in the story, and ends with what would change it.

Status: post 1 is built (posts/2026-11-air). The others are planned from analyses that already exist in
south-asia-smog, south-asia-groundwater and uib-snow-cover, unless marked "needs".

---

## 1. Smog has no border (built, 10 slides)
One haze over both Punjabs; why winter traps it; what it costs (cigarettes, years of life); fires on both sides;
the groundwater law that moved burning into November; the falling water table; one airshed, one plan.

Caption: in posts/2026-11-air/caption.txt (generated from slides.tex).
Tags: #SmogHasNoBorder #Punjab #AirPollution #Groundwater #SouthAsia

## 2. Every breath a cigarette
A district map of South Asia coloured by the cigarette equivalent of each district's air (satellite PM2.5, population
weighted); the people living above 3, 4 and 5 cigarettes a day, by country; Lahore, Delhi, Dhaka, Peshawar and
Kathmandu year by year to 2026; years of life expectancy lost; who breathes the worst air: children, outdoor workers,
the urban poor, people living beside kilns, highways and plants.
Data: south-asia-smog steps 50 and 52 (satellite PM2.5 to 2022, ground-scaled to 2026).

Caption: More than half a billion people in South Asia breathe air worth more than three cigarettes a day, whether
they smoke or not. This map shows the cigarette equivalent of the air in every district from Peshawar to Dhaka, and
the years of life it takes. The burden follows the Indo-Gangetic plain, not national borders, and it falls hardest on
people who work outdoors, live beside highways, kilns and power stations, and cannot buy clean air indoors.
Tags: #EveryBreath #AirQuality #PublicHealth #SouthAsia #EnvironmentalJustice

## 3. Coal's long shadow
Sulphur dioxide and nitrogen dioxide hotspots from Sentinel-5P mapped against the coal plants that cause them
(Singrauli and Korba in India, Thar and Sahiwal in Pakistan, the plants around Dhaka); who owns them and who sells the
power; the districts downwind; nitrogen dioxide and childhood asthma.
Data: south-asia-smog steps 31 (hotspots), 51 (NO2 and asthma), power_plants.csv (WRI database).

Caption: From space, coal power stations draw their own maps: plumes of sulphur dioxide over Singrauli and Korba, over
Thar and Sahiwal. We matched Sentinel-5P satellite measurements to the plants that emit them and the districts that
breathe them. The electricity lights cities hundreds of kilometres away; the pollution stays with the villages around
the plant.
Tags: #CoalsLongShadow #EnergyJustice #Sentinel5P #AirPollution #SouthAsia

## 4. Downwind: Kathmandu and Dhaka
How winter haze from the plain reaches the Kathmandu valley and the Bengal delta; the valley as a bowl that holds smoke;
Dhaka's own kilns and traffic; countries that breathe their larger neighbours' emissions and have no say in them.
Data: south-asia-smog episode grids, city_daily.csv, monthly AOD grids.

Caption: Nepal and Bangladesh did not plant Punjab's rice or build Delhi's power stations, but every winter their
capitals breathe part of the plain's smoke. Satellite maps follow the haze down the Ganges to the Bengal delta and up
into the Kathmandu valley, where the mountains hold it in. Clean air in South Asia is a regional question, and the
smaller countries deserve a seat where it is decided.
Tags: #Downwind #Kathmandu #Dhaka #TransboundaryPollution #SouthAsianSolidarity

## 5. Dust, heat and the dry season
Before the monsoon the haze changes character: desert dust from the Thar, Balochistan and Arabia, lifted by heat and
wind. Aerosol through the year; how dust differs from smoke; the role of drying land and degraded rangeland.
Data: south-asia-smog monthly AOD and UV aerosol index grids, MERRA-2 dust (needs extraction for 2023-2026).

Caption: Not all of South Asia's haze is smoke. From April to June dust from the Thar, Balochistan and the Arabian
peninsula fills the sky, and satellites can tell the two apart. This is the dry-season half of the story: heat, wind,
degraded land and the dust that crosses every border before the monsoon washes it out.
Tags: #DustSeason #Thar #Balochistan #ClimateChange #SouthAsia

## 6. Smoke on the snow
Black carbon from the plains and its route to the Himalaya and Karakoram: mostly before the monsoon, when air mixes
deep and winds blow upslope; what darker snow does; what our snow-cover record shows, including the Karakoram, where
snow is lengthening; why the water of a billion people links Lahore's smoke to Tibet's glaciers.
Data: uib-snow-cover (range atlas, trends), Hugonnet glacier change, south-asia-smog AOD and UVAI; published black-carbon
deposition studies (to cite, with seasons).

Caption: The Third Pole holds more ice than anywhere outside the poles, and its rivers reach a quarter of humanity.
Soot from South Asia's fires and fuels settles on its snow, mostly in spring, darkening it and speeding the melt. We
traced the season and route of that soot and set it against twenty-five years of satellite snow records, range by
range. One body of air, one body of water, from the plains to Tibet.
Tags: #ThirdPole #BlackCarbon #Glaciers #Himalaya #ClimateJustice

## 7. Who counts the air
Where the air is measured and where it is not: ground monitors per million people by country and district; the
cities with dozens of sensors and the districts with none; what satellites can fill and what they cannot; the
politics of public data, from the US consulate monitors to closed government portals.
Data: south-asia-smog openaq_sensors.csv, openaq_region_sensors.csv, exposure tables.

Caption: You cannot fight what is not measured. Delhi has dozens of public air monitors; many districts of the plain
with millions of people have none, and some data are published late or not at all. We mapped where South Asia's air is
counted and where it is not, and what satellites can and cannot fill. Open, shared, real-time data is the first demand.
Tags: #WhoCountsTheAir #OpenData #AirQuality #SouthAsia #PublicHealth

## 8. The seasons of burning
Why farmers burn: the rice-wheat rotation, the two-week window, the cost of machines and labour, procurement policy,
debt; fires that now burn later in the day, after the satellites pass; the farmers' protests of 2020-21 and what they
said about who pays for clean air; alternatives that work, with the evidence for each.
Data: south-asia-smog steps 03 (overpass timing), 60-61 (timing and the 2009 laws), fire_lag.csv; 2026 season fires
(needs: Earth Engine quota or a FIRMS key).

Caption: Every autumn the same question returns: why do farmers burn? The answer is in the calendar and the ledger, not
in the farmers. We follow the season from the rice harvest to wheat sowing, show how burning has moved later in the
year and later in the day, and set out what it would cost to stop it and who should pay. Clean air cannot be bought
with fines on the poorest people in the chain.
Tags: #SeasonsOfBurning #Farmers #Punjab #FoodSystems #ClimateJustice

---

## How each post is built (the same tool every time)
1. Copy posts/_template to posts/<yyyy-mm-topic>.
2. Write build/post_<topic>_figures.py (figures in the v3 palette and numbers.json); run it.
3. Write slides.tex (caption, tags, slides); start the watcher:
       python build/azadi_post.py web/brand/azadi/posts/<folder> --watch
   Every save re-renders the changed slides, caption.txt and all_slides.jpg.
4. Check all_slides.jpg; post NN_ig.jpg (1080 x 1350) with caption.txt.
