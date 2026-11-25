
## 2026-11-25 16:27:53

first recorded version

## 2026-11-25 16:28:49

```diff
--- before
+++ after
@@ -4,0 +5,2 @@
+% allow: most, low, spring, winter, high, cheap (most ice outside the poles is the region's definition; the rest are quantified or plain seasons)
+% Cumulative CO2 since 1850: US about 20%, India about 3% (Carbon Brief, 2021).
@@ -44 +46 @@
-\alt{Map of glacial lakes across the Third Pole, with lakes that appeared between 2008 and 2017 highlighted, most of them in the Himalaya and southeastern Tibet.}
+\alt{Map of glacial lakes across the Third Pole, with lakes that appeared between 2008 and 2017 highlighted, in the Himalaya and southeastern Tibet.}
@@ -57 +59 @@
-{{dams_near_glof}} dams lie within 30 kilometres of a place where an outburst flood has already happened. The large database records only built dams with known positions; the hydropower boom in Nepal, Uttarakhand, Sikkim and Gilgit-Baltistan has put many smaller plants in the same valleys.
+{{dams_near_glof}} dams lie within 30 kilometres of a place where an outburst flood has already happened. The large database records only built dams with known positions; the hydropower boom in Nepal, Uttarakhand, Sikkim and Gilgit-Baltistan has put smaller plants, not in this database, in the same valleys.
@@ -67 +69 @@
-The database maps {{dams_n}} dams in the mountains and their rivers' upper reaches, {{dams_100m}} of them over 100 metres high. Of the {{dams_dated}} with a recorded year, {{dams_2000_pct}} were built since 2000, most on the upper Yangtze, Mekong and Salween.
+The database maps {{dams_n}} dams in the mountains and their rivers' upper reaches, {{dams_100m}} of them over 100 metres high. Of the {{dams_dated}} with a recorded year, {{dams_2000_pct}} were built since 2000, 245 of those 298 in China, on the upper Yangtze, Mekong and Salween.
@@ -121,3 +123 @@
-Glacier and snow loss trace mainly to the world's cumulative emissions, most of them from rich countries. Groundwater depletion, the sinking of Karachi and Lahore, landslides on new roads and the dam boom trace to decisions made in the region: what is grown and for whom, what is built and who profits.
-
-Both are the same economy: growth that burns fuel abroad and mines water, slopes and rivers at home.
+Glacier and snow loss trace to the world's cumulative emissions: since 1850 the United States emitted about 20% of all carbon dioxide, India about 3%. Groundwater loss, sinking cities, landslides on new roads and the dam boom trace to decisions made here: what is grown, what is built, who profits.
@@ -148 +148 @@
-Snow, groundwater, air and the Astore road are our analyses of MODIS, GRACE, satellite PM2.5 and Copernicus elevation. Lakes from Hi-MAG; floods from the GLOF database v4.2; dams from Global Dam Watch v1.0, which misses many dams built or planned since 2020; snow leopards from GBIF. ICIMOD's HI-WISE assessment (2023), Snow Update (2026) and COP31 statements. Events from news and scientific reports.
+Snow, groundwater, air and the Astore road are our analyses of MODIS, GRACE, satellite PM2.5 and Copernicus elevation. Lakes from Hi-MAG; floods from the GLOF database v4.2; dams from Global Dam Watch v1.0, which misses dams built or planned since 2020; snow leopards from GBIF. ICIMOD's HI-WISE assessment (2023), Snow Update (2026) and COP31 statements. Events from news and scientific reports.
```

## 2026-11-25 17:22:00

```diff
--- before
+++ after
@@ -41,0 +42,10 @@
+
+\slide{figure}{fig_icimod_check.png}
+\kicker{Checking ICIMOD · snow in 2026}
+\title{Same question, different answer}
+\alt{Bar chart of snow persistence each November-to-March season from 2002-03 to 2025-26 across the whole Third Pole, as percent above or below normal from our analysis, with ICIMOD's figure of 27 percent below normal for 2025-26 marked as a gold diamond; our bar for that season is 9 percent below.}
+\source{MODIS Terra eight-day snow, 2002–2026, our analysis; ICIMOD Snow Update 2026}
+
+Each bar is one winter's snow persistence, the share of the season with snow on the ground, above or below the 2004–2023 average, across the whole Third Pole. Our method catches the dry winter of 2017–18 and the heavy snow of 2018–19.
+
+For 2025–26 we find 9% below normal; ICIMOD reports 27% below and a fourth low year, which we do not see. ICIMOD counts 12 Hindu Kush Himalaya basins with daily images; we cover the Tian Shan and inner Tibet too, with eight-day images that smooth out lows. The next step is to repeat their exact basins and product.
```

## 2026-11-25 17:22:18

```diff
--- before
+++ after
@@ -49 +49 @@
-Each bar is one winter's snow persistence, the share of the season with snow on the ground, above or below the 2004–2023 average, across the whole Third Pole. Our method catches the dry winter of 2017–18 and the heavy snow of 2018–19.
+Bars: share of each November–March with snow on the ground, as % above or below the 2004–2023 average, across the Third Pole. We find 2025–26 9% below normal; ICIMOD reports 27% below and a fourth low year, which we do not see.
@@ -51 +51 @@
-For 2025–26 we find 9% below normal; ICIMOD reports 27% below and a fourth low year, which we do not see. ICIMOD counts 12 Hindu Kush Himalaya basins with daily images; we cover the Tian Shan and inner Tibet too, with eight-day images that smooth out lows. The next step is to repeat their exact basins and product.
+ICIMOD covers 12 Himalayan basins with daily images; we include the Tian Shan and inner Tibet, with eight-day images that smooth out lows. Next: repeat their basins and product.
```

## 2026-11-25 17:37:35

```diff
--- before
+++ after
@@ -5 +5 @@
-% allow: most, low, spring, winter, high, cheap (most ice outside the poles is the region's definition; the rest are quantified or plain seasons)
+% allow: some, most, low, spring, winter, high, cheap (most ice outside the poles is the region's definition; the rest are quantified or plain seasons)
@@ -32,0 +33,9 @@
+\slide{text}{}
+\kicker{Words we use · a short glossary}
+\title{Reading the mountains}
+\alt{Glossary slide explaining glacier, moraine, glacial lake outburst flood, permafrost, aquifer and snow persistence in plain words.}
+
+A glacier is ice that builds up from years of snow and flows slowly downhill. As it moves it pushes rock and mud ahead and to its sides; the ridges it leaves are called moraines. A glacial lake outburst flood happens when a lake held back by a moraine or by ice breaks through it and empties in hours.
+
+Permafrost is ground that stays frozen for two years or more. An aquifer is rock or sand under the ground that holds water, the water wells draw. Snow persistence is the share of a season that snow stays on the ground.
+
@@ -59 +68 @@
-As glaciers retreat, meltwater pools behind the loose rock they leave. The number of glacial lakes rose from 12,593 in 2008 to 15,348 in 2017. When a moraine dam breaks, the lake empties in hours.
+As glaciers melt back, water collects in the hollows they leave, held in by moraines, the heaps of loose rock the ice once pushed. The number of these lakes rose from 12,593 in 2008 to 15,348 in 2017. A moraine is not built to hold water; when one gives way, the lake empties in hours.
@@ -89 +98 @@
-Below the mountains, nine regions lose groundwater beyond the measurement uncertainty, about 28 cubic kilometres a year. Under Indian Punjab, Haryana and Delhi the store falls by 3.4 centimetres of water a year.
+Below the mountains, the water stored in the ground is falling. Two satellites called GRACE weigh it from space by sensing tiny changes in gravity: nine regions lose groundwater beyond the measurement uncertainty, about 28 cubic kilometres a year. Under Indian Punjab, Haryana and Delhi the store falls by 3.4 centimetres of water a year.
@@ -107 +116 @@
-Only {{sl_n}} snow leopard records with coordinates exist in the open global database for the whole region: the cat is known from where people looked, not where it lives. ICIMOD finds 67% of the region's ecoregions and 39% of its four biodiversity hotspots outside protected areas.
+Only {{sl_n}} snow leopard records with coordinates exist in the open global database for the whole region: the cat is known from where people looked, not where it lives. ICIMOD finds 67% of the region's ecoregions, the distinct kinds of natural landscape, and 39% of its four biodiversity hotspots outside protected areas.
@@ -120 +129 @@
-\kicker{People · disasters and struggles}
+\kicker{People · 1984 to 2026}
@@ -122,2 +131,2 @@
-\alt{Shaded relief map of the western and central Himalaya with red circles for disasters and blue squares for struggles: Attabad 2010, Diamer-Bhasha, Siachen, Leh 2025, Kedarnath 2013, Chamoli 2021, Joshimath 2023, Melamchi 2021, Thame 2024, South Lhonak 2023, Okara and Cholistan.}
-\source{News and scientific reports, 2010–2025}
+\alt{Shaded relief map of the Third Pole from the Amu Darya to the Brahmaputra with 21 numbered circles: red for disasters, blue for people's struggles and gold for big projects. The numbers are explained on the next two slides.}
+\source{News and scientific reports, 1984–2026}
@@ -125 +134,29 @@
-The floods at Kedarnath, Chamoli, Melamchi, Thame and South Lhonak struck valleys reshaped by roads, tunnels and dams. At Attabad, people who protested for the landslide's displaced were jailed; at Joshimath, residents blame a power tunnel for their sinking town; in Leh in 2025, four were killed at a protest for land and self-rule.
+Each numbered circle is an event: red for a disaster, blue for a struggle over land, water or rule, gold for a big project changing a river or a mountain. Lines join circles moved apart for clarity to their true place.
+
+The next two slides say what happened at each.
+
+\slide{text}{}
+\kicker{The key · disasters}
+\title{Disasters, 1 to 9}
+\alt{Text key listing disasters 1 to 9 on the map, from Tarbela T-5 in 2026 to South Lhonak in 2023.}
+
+1 Tarbela T-5, 2026: rock collapses into the new power tunnel; river releases raised 162%. 2 Attabad, 2010: a landslide blocks the Hunza River and its lake drowns villages; protesters for the displaced were jailed. 3 Astore, 2026: a July cloudburst at Lous Bala floods homes and fields. 4 Kedarnath, 2013: a lake above the temple town bursts in monsoon rain; thousands killed. 5 Chamoli, 2021: rock and ice fall from a peak; the flood wrecks two hydropower plants. 6 Langtang, 2026: glacier ice and a landslide crash into the valley; at least 903 dead and thousands missing. 7 Melamchi, 2021: a monsoon flood of mud and boulders buries the town. 8 Thame, 2024: a glacial lake bursts and buries a Sherpa village below Everest. 9 South Lhonak, 2023: a glacial lake bursts and sweeps away the Teesta-III dam.
+
+\slide{text}{}
+\kicker{The key · struggles and projects}
+\title{Struggles and projects, 10 to 21}
+\alt{Text key listing people's struggles 10 to 17 and big projects 18 to 21 on the map.}
+
+10 Cholistan, 2025: Sindh's farmers stop six canals planned for desert corporate farms. 11 Okara, 2001: tenant farmers resist eviction from military farms; eight killed. 12 Muzaffarabad, 2019: Darya Bachao, Muzaffarabad Bachao: save the river, against the Neelum diversion. 13 Diamer-Bhasha, 2025: 4,200+ families face displacement; compensation protests in Chilas. 14 Rawalakot, 2026: the Awami Action Committee is banned; dozens of protesters killed. 15 Siachen, 1984: Indian and Pakistani armies have occupied the glacier since 1984. 16 Leh, 2025: protest for land rights and self-rule in Ladakh; four killed. 17 Joshimath, 2023: the town cracks and sinks; residents blame a power tunnel.
+
+18 Qosh Tepa, 2023: an Afghan canal to take up to a third of the Amu Darya. 19 Neelum-Jhelum, 2018: 969 MW plant diverts the Neelum; shut since its 2024 tunnel collapse. 20 Kumtor, 1997: a gold mine digs through glacier ice in the Tian Shan. 21 Medog, 2025: China begins a 60 GW dam on the Yarlung Tsangpo, 50 km above India.
+
+\slide{figure}{fig_science_military.png}
+\kicker{Who watches the mountains}
+\title{Soldiers and scientists}
+\alt{Shaded relief map of the Third Pole with small red dots for military land recorded on open maps, dense along borders and in Kashmir, and green triangles for research and conservation sites, much fewer.}
+\source{Overture Maps, November 2026, from OpenStreetMap and other open sources}
+
+Red dots are military land recorded on open maps; green triangles are research and conservation sites. Inside the high mountains, {{mil_tp}} military sites are mapped against {{sci_tp}} research sites.
+
+Open maps record what volunteers and companies chose to map, so neither count is complete. Among the science sites are ICIMOD in Kathmandu, the Pyramid station near Everest and the Indian observatory at Hanle.
```

## 2026-11-25 17:37:57

```diff
--- before
+++ after
@@ -5 +5 @@
-% allow: some, most, low, spring, winter, high, cheap (most ice outside the poles is the region's definition; the rest are quantified or plain seasons)
+% allow: some, most, cheap, low, spring, winter, high, cheap (most ice outside the poles is the region's definition; the rest are quantified or plain seasons)
@@ -38 +38 @@
-A glacier is ice that builds up from years of snow and flows slowly downhill. As it moves it pushes rock and mud ahead and to its sides; the ridges it leaves are called moraines. A glacial lake outburst flood happens when a lake held back by a moraine or by ice breaks through it and empties in hours.
+A glacier is ice that builds up from years of snow and flows downhill, a few metres to a few hundred metres a year. As it moves it pushes rock and mud ahead and to its sides; the ridges it leaves are called moraines. A glacial lake outburst flood happens when a lake held back by a moraine or by ice breaks through it and empties in hours.
@@ -58 +58 @@
-Bars: share of each November–March with snow on the ground, as % above or below the 2004–2023 average, across the Third Pole. We find 2025–26 9% below normal; ICIMOD reports 27% below and a fourth low year, which we do not see.
+Bars: snow persistence each winter, % above or below the 2004–2023 average. We find 2025–26 9% below normal; ICIMOD reports 27% and a fourth low year.
@@ -60 +60 @@
-ICIMOD covers 12 Himalayan basins with daily images; we include the Tian Shan and inner Tibet, with eight-day images that smooth out lows. Next: repeat their basins and product.
+They count 12 Himalayan basins with daily images; we add the Tian Shan and inner Tibet, with eight-day images that smooth out lows.
@@ -157 +157 @@
-\alt{Shaded relief map of the Third Pole with small red dots for military land recorded on open maps, dense along borders and in Kashmir, and green triangles for research and conservation sites, much fewer.}
+\alt{Shaded relief map of the Third Pole with small red dots for military land recorded on open maps, dense along borders and in Kashmir, and green triangles for research and conservation sites.}
```

## 2026-11-25 17:38:21

```diff
--- before
+++ after
@@ -38 +38 @@
-A glacier is ice that builds up from years of snow and flows downhill, a few metres to a few hundred metres a year. As it moves it pushes rock and mud ahead and to its sides; the ridges it leaves are called moraines. A glacial lake outburst flood happens when a lake held back by a moraine or by ice breaks through it and empties in hours.
+A glacier is ice that builds up from years of snow and flows downhill, from under 10 to over 100 metres a year. As it moves it pushes rock and mud ahead and to its sides; the ridges it leaves are called moraines. A glacial lake outburst flood happens when a lake held back by a moraine or by ice breaks through it and empties in hours.
@@ -98 +98 @@
-Below the mountains, the water stored in the ground is falling. Two satellites called GRACE weigh it from space by sensing tiny changes in gravity: nine regions lose groundwater beyond the measurement uncertainty, about 28 cubic kilometres a year. Under Indian Punjab, Haryana and Delhi the store falls by 3.4 centimetres of water a year.
+The GRACE satellites weigh underground water from space through tiny changes in gravity. Nine regions lose it beyond the measurement uncertainty, about 28 cubic kilometres a year; under Indian Punjab, Haryana and Delhi, 3.4 centimetres of water a year.
```

## 2026-11-25 17:54:06

```diff
--- before
+++ after
@@ -26 +26 @@
-\title{A mountain system under strain}
+\title{Ecological and social problems of the Third Pole}
@@ -35 +35 @@
-\title{Reading the mountains}
+\title{Glossary}
@@ -44 +44 @@
-\title{Less snow, sooner gone}
+\title{Change in snow-cover days, 2001–2025}
@@ -54 +54 @@
-\title{Same question, different answer}
+\title{Our check of ICIMOD's 2026 snow figure}
@@ -64 +64 @@
-\title{Lakes behind loose dams}
+\title{Glacial lakes, 2008 and 2017}
@@ -84 +84 @@
-\title{A boom in dams}
+\title{Dams built since 2000}
@@ -94 +94 @@
-\title{Aquifers pumped dry}
+\title{Groundwater loss under the plains}
@@ -104 +104 @@
-\title{Smog against the mountains}
+\title{Winter air pollution below the Himalaya}
@@ -112 +112 @@
-\title{Habitat between dams}
+\title{Snow leopard records and dams}
@@ -122 +122 @@
-\title{Built to fail}
+\title{Hazards along the Astore road}
@@ -130 +130 @@
-\title{Who pays, who resists}
+\title{Disasters, struggles and projects, 1984–2026}
@@ -156 +156 @@
-\title{Soldiers and scientists}
+\title{Military and research sites on open maps}
@@ -166 +166 @@
-\title{Whose emissions, whose extraction}
+\title{Which causes the evidence supports}
@@ -174 +174 @@
-\title{An eco-socialist programme}
+\title{Proposals: water, land and rivers}
@@ -183 +183 @@
-\title{A South Asian solidarity}
+\title{Proposals: finance and regional cooperation}
```

## 2026-11-25 18:26:04

```diff
--- before
+++ after
@@ -26,0 +27 @@
+\urdu{تیسرا قطب: ماحولیاتی اور سماجی مسائل}
```

## 2026-11-25 18:41:13

```diff
--- before
+++ after
@@ -139 +139 @@
-\slide{text}{}
+\slide{list}{}
@@ -141,6 +141,22 @@
-\title{Disasters, 1 to 9}
-\alt{Text key listing disasters 1 to 9 on the map, from Tarbela T-5 in 2026 to South Lhonak in 2023.}
-
-1 Tarbela T-5, 2026: rock collapses into the new power tunnel; river releases raised 162%. 2 Attabad, 2010: a landslide blocks the Hunza River and its lake drowns villages; protesters for the displaced were jailed. 3 Astore, 2026: a July cloudburst at Lous Bala floods homes and fields. 4 Kedarnath, 2013: a lake above the temple town bursts in monsoon rain; thousands killed. 5 Chamoli, 2021: rock and ice fall from a peak; the flood wrecks two hydropower plants. 6 Langtang, 2026: glacier ice and a landslide crash into the valley; at least 903 dead and thousands missing. 7 Melamchi, 2021: a monsoon flood of mud and boulders buries the town. 8 Thame, 2024: a glacial lake bursts and buries a Sherpa village below Everest. 9 South Lhonak, 2023: a glacial lake bursts and sweeps away the Teesta-III dam.
-
-\slide{text}{}
+\title{Disasters on the map, 1 to 9}
+\alt{Key to the map: disasters 1 to 9, each with place, year and what happened.}
+
+1 [d] Tarbela T-5, 2026: Rock collapse floods the new power tunnel
+
+2 [d] Attabad, 2010: Landslide dams the Hunza; lake drowns villages
+
+3 [d] Astore, 2026: July cloudburst floods homes at Lous Bala
+
+4 [d] Kedarnath, 2013: Lake outburst and floods; thousands killed
+
+5 [d] Chamoli, 2021: Rock-ice avalanche wrecks two power plants
+
+6 [d] Langtang, 2026: Glacier and landslide; 903+ dead, thousands missing
+
+7 [d] Melamchi, 2021: Debris flood buries the town
+
+8 [d] Thame, 2024: Glacial lake outburst buries a Sherpa village
+
+9 [d] South Lhonak, 2023: Glacial lake outburst destroys Teesta-III dam
+
+\slide{list}{}
@@ -149,5 +165,25 @@
-\alt{Text key listing people's struggles 10 to 17 and big projects 18 to 21 on the map.}
-
-10 Cholistan, 2025: Sindh's farmers stop six canals planned for desert corporate farms. 11 Okara, 2001: tenant farmers resist eviction from military farms; eight killed. 12 Muzaffarabad, 2019: Darya Bachao, Muzaffarabad Bachao: save the river, against the Neelum diversion. 13 Diamer-Bhasha, 2025: 4,200+ families face displacement; compensation protests in Chilas. 14 Rawalakot, 2026: the Awami Action Committee is banned; dozens of protesters killed. 15 Siachen, 1984: Indian and Pakistani armies have occupied the glacier since 1984. 16 Leh, 2025: protest for land rights and self-rule in Ladakh; four killed. 17 Joshimath, 2023: the town cracks and sinks; residents blame a power tunnel.
-
-18 Qosh Tepa, 2023: an Afghan canal to take up to a third of the Amu Darya. 19 Neelum-Jhelum, 2018: 969 MW plant diverts the Neelum; shut since its 2024 tunnel collapse. 20 Kumtor, 1997: a gold mine digs through glacier ice in the Tian Shan. 21 Medog, 2025: China begins a 60 GW dam on the Yarlung Tsangpo, 50 km above India.
+\alt{Key to the map: people's struggles 10 to 17 and big projects 18 to 21, each with place, year and what happened.}
+
+10 [s] Cholistan, 2025: Sindh's farmers stop six desert canals
+
+11 [s] Okara, 2001: Tenants resist eviction from military farms
+
+12 [s] Muzaffarabad, 2019: Darya Bachao: protest against the Neelum diversion
+
+13 [s] Diamer-Bhasha, 2025: 4,200+ families face displacement
+
+14 [s] Rawalakot, 2026: Action Committee banned; dozens of protesters killed
+
+15 [s] Siachen, 1984: Two armies on a glacier since 1984
+
+16 [s] Leh, 2025: Protest for land rights and self-rule; four killed
+
+17 [s] Joshimath, 2023: Town cracks and sinks; residents blame a tunnel
+
+18 [p] Qosh Tepa, 2023: Canal to take up to a third of the Amu Darya
+
+19 [p] Neelum-Jhelum, 2018: Diverts the Neelum; shut since 2024
+
+20 [p] Kumtor, 1997: Gold mine digs through glacier ice
+
+21 [p] Medog, 2025: 60 GW dam begun on the Yarlung Tsangpo
```

## 2026-11-25 18:42:32

```diff
--- before
+++ after
@@ -182,0 +183,5 @@
+\slide{list}{}
+\kicker{The key · projects}
+	itle{Big projects on the map, 18 to 21}
+lt{Key to the map: big projects 18 to 21, each with place, year and what it does.}
+
```

## 2026-11-25 18:45:21

```diff
--- before
+++ after
@@ -185,2 +185,2 @@
-	itle{Big projects on the map, 18 to 21}
-lt{Key to the map: big projects 18 to 21, each with place, year and what it does.}
+\title{Big projects on the map, 18 to 21}
+\alt{Key to the map: big projects 18 to 21, each with place, year and what it does.}
```

## 2026-11-25 18:47:21

```diff
--- before
+++ after
@@ -164 +164 @@
-\title{Struggles and projects, 10 to 21}
+\title{People's struggles on the map, 10 to 17}
```

## 2026-11-25 18:56:05

```diff
--- before
+++ after
@@ -17,0 +18 @@
+% allow: slowly, many, large, spring, winter, heavily, highest, fastest, recently
@@ -19 +20 @@
-The Third Pole, the mountains from the Hindu Kush to the Hengduan, holds the most ice outside the poles and feeds rivers on which nearly two billion people depend, by ICIMOD's count. We mapped what our satellite work and the open records show going wrong for its ice, water, air, rivers, wildlife and people, which of these problems trace to whose emissions and whose extraction, and what a South Asian eco-socialist politics would do about them.
+The Third Pole is the mountain region that stretches from the Hindu Kush and Karakoram through the Himalaya to the Tibetan Plateau, the Tian Shan and the Hengduan mountains. It holds more ice than anywhere outside the Arctic and Antarctica, and ICIMOD estimates that nearly two billion people depend on the rivers that rise there. These slides map, one at a time, the problems that our own satellite analyses and open records show in its snow, glaciers, water, air, rivers and communities. They then examine which problems are caused by global emissions and which by decisions taken in the region, and set out what an eco-socialist politics in South Asia proposes in response.
@@ -21 +22 @@
-\keywords{Third Pole, Hindu Kush Himalaya, glaciers, snow, glacial lake outburst floods, permafrost, groundwater, dams, hydropower, snow leopard, biodiversity, eco-socialism, climate justice, Indus, ICIMOD}
+\keywords{Third Pole, Hindu Kush Himalaya, glaciers, snow, glacial lake outburst floods, permafrost, groundwater, dams, hydropower, biodiversity, eco-socialism, climate justice, Indus, Langtang, ICIMOD}
@@ -28,5 +29,5 @@
-\alt{Cover slide titled A mountain system under strain, introducing maps of ecological and community problems across the Third Pole.}
-
-The Third Pole is the mountain system from the Hindu Kush and Karakoram through the Himalaya to the Tibetan Plateau, the Tian Shan and the Hengduan. Its snow and ice feed the Indus, Ganges, Brahmaputra, Yangtze, Mekong and the other great rivers of the 12 basins ICIMOD tracks.
-
-These slides map its problems one by one, then ask who causes them and what should be done.
+\alt{Cover slide titled Ecological and social problems of the Third Pole, introducing maps of changes in snow, glaciers, water, air, rivers and communities across the mountain region.}
+
+The Third Pole is the mountain region from the Hindu Kush and Karakoram, through the Himalaya, to the Tibetan Plateau, the Tian Shan and the Hengduan mountains. The snow and ice stored there feed the Indus, Ganges, Brahmaputra, Yangtze, Mekong and the other large rivers of the twelve river basins that ICIMOD monitors.
+
+Each of the following slides maps one problem and gives the evidence for it, and the final slides ask what causes these problems and what should be done about them.
@@ -39,3 +40,3 @@
-A glacier is ice that builds up from years of snow and flows downhill, from under 10 to over 100 metres a year. As it moves it pushes rock and mud ahead and to its sides; the ridges it leaves are called moraines. A glacial lake outburst flood happens when a lake held back by a moraine or by ice breaks through it and empties in hours.
-
-Permafrost is ground that stays frozen for two years or more. An aquifer is rock or sand under the ground that holds water, the water wells draw. Snow persistence is the share of a season that snow stays on the ground.
+A glacier is a body of ice that forms from snow compressed over many years and flows slowly downhill, at speeds from under 10 to over 100 metres a year. As it moves, it pushes rock and mud in front of it and along its sides, and the ridges of loose debris it leaves behind are called moraines. A glacial lake outburst flood occurs when a lake held back by a moraine or by ice breaks through that barrier and empties within hours.
+
+Permafrost is ground that stays frozen for at least two years in a row. An aquifer is a layer of rock, sand or gravel underground that holds water, and it is the source that wells and tube wells draw from. Snow persistence is the share of a season during which snow covers the ground.
@@ -49,13 +50,3 @@
-Days with snow on the ground fell in five of six ranges, by 1.7 a decade on the Tibetan Plateau to 4.0 in the Tian Shan; only the Karakoram gained, 3.9. Snow melts into rivers in spring, before glacier melt, and feeds the first irrigation of the year.
-
-ICIMOD measured snow persistence 27% below normal from November 2025 to March 2026, the fourth low year in a row.
-
-\slide{figure}{fig_icimod_check.png}
-\kicker{Checking ICIMOD · snow in 2026}
-\title{Our check of ICIMOD's 2026 snow figure}
-\alt{Bar chart of snow persistence each November-to-March season from 2002-03 to 2025-26 across the whole Third Pole, as percent above or below normal from our analysis, with ICIMOD's figure of 27 percent below normal for 2025-26 marked as a gold diamond; our bar for that season is 9 percent below.}
-\source{MODIS Terra eight-day snow, 2002–2026, our analysis; ICIMOD Snow Update 2026}
-
-Bars: snow persistence each winter, % above or below the 2004–2023 average. We find 2025–26 9% below normal; ICIMOD reports 27% and a fourth low year.
-
-They count 12 Himalayan basins with daily images; we add the Tian Shan and inner Tibet, with eight-day images that smooth out lows.
+The map shows, for each mountain range, how the number of days with snow on the ground changed each decade between 2001 and 2025, measured from daily MODIS satellite images. Red ranges lost snow days and blue ranges gained them. Snow days fell in five of the six ranges, by 1.7 days a decade on the Tibetan Plateau and by 4.0 days in the Tian Shan, while the Karakoram gained 3.9 days a decade.
+
+Melting snow reaches the rivers in spring, weeks before glacier ice begins to melt, and it supplies the first irrigation water of the year to farms from Chitral to the Kabul valley.
@@ -69,3 +60,3 @@
-As glaciers melt back, water collects in the hollows they leave, held in by moraines, the heaps of loose rock the ice once pushed. The number of these lakes rose from 12,593 in 2008 to 15,348 in 2017. A moraine is not built to hold water; when one gives way, the lake empties in hours.
-
-The outburst flood database records 1,386 such floods in the region since 1833, 603 of them since 2010; better satellite detection explains part of that rise.
+Each dot is a glacial lake mapped from satellite images, and the coloured dots are lakes that appeared between 2008 and 2017. As glaciers retreat, meltwater collects in the hollows they leave behind, held in place by moraines that were never formed to hold water. The number of glacial lakes in the region rose from 12,593 in 2008 to 15,348 in 2017.
+
+In May 2022 a lake dammed by the Shishper glacier in Hunza drained suddenly and destroyed the bridge on the Karakoram Highway at Hassanabad. The outburst flood database lists 1,386 such floods in the region since 1833, of which 603 have occurred since 2010, although better satellite monitoring accounts for part of that increase.
@@ -79,3 +70,3 @@
-{{dams_near_glof}} dams lie within 30 kilometres of a place where an outburst flood has already happened. The large database records only built dams with known positions; the hydropower boom in Nepal, Uttarakhand, Sikkim and Gilgit-Baltistan has put smaller plants, not in this database, in the same valleys.
-
-In October 2023 the South Lhonak lake in Sikkim burst and swept away the 1,200-megawatt Teesta-III dam at Chungthang.
+Blue dots are recorded outburst floods, grey dots are dams, and red triangles are the {{dams_near_glof}} dams that lie within 30 kilometres of a place where an outburst flood has already occurred. The dam database includes only large dams with known positions, so the many smaller hydropower plants built recently in Nepal, Uttarakhand, Sikkim and Gilgit-Baltistan are not shown, although many of them stand in the same valleys.
+
+In October 2023, a flood from South Lhonak Lake in Sikkim destroyed the 1,200-megawatt Teesta-III dam at Chungthang.
@@ -84 +75 @@
-\kicker{Rivers · cut into pieces}
+\kicker{Rivers and dams}
@@ -89,3 +80,3 @@
-The database maps {{dams_n}} dams in the mountains and their rivers' upper reaches, {{dams_100m}} of them over 100 metres high. Of the {{dams_dated}} with a recorded year, {{dams_2000_pct}} were built since 2000, 245 of those 298 in China, on the upper Yangtze, Mekong and Salween.
-
-Each dam stops fish, sediment and the floods that build farmland downstream, and floods the valley floors where mountain people farm.
+Each circle is a dam, sized by its height and coloured by the year it was completed. The database records {{dams_n}} dams in the mountains and the upper reaches of their rivers, {{dams_100m}} of them more than 100 metres high. Of the {{dams_dated}} dams with a known construction year, {{dams_2000_pct}} were built after 2000, and 245 of those 298 recent dams are in China, on the upper Yangtze, Mekong and Salween.
+
+A dam blocks the movement of fish and holds back the sediment and seasonal floods that renew farmland downstream, and its reservoir covers the valley floor that mountain communities farm.
@@ -99,3 +90,3 @@
-The GRACE satellites weigh underground water from space through tiny changes in gravity. Nine regions lose it beyond the measurement uncertainty, about 28 cubic kilometres a year; under Indian Punjab, Haryana and Delhi, 3.4 centimetres of water a year.
-
-The cause is pumping, not the weather: free or cheap electricity for tube wells, and a rice and wheat economy built for state procurement and export.
+The GRACE satellites measure the mass of water stored underground by detecting small changes in the Earth's gravity. The map shows the average yearly change from 2002 to 2025 for each region, in centimetres of water. Nine regions lost groundwater by more than the measurement uncertainty, together about 28 cubic kilometres a year, and the fastest loss, 3.4 centimetres a year, is under Indian Punjab, Haryana and Delhi.
+
+This loss is caused by pumping rather than by changes in rainfall: electricity for tube wells is free or heavily subsidised, and the state buys rice and wheat at guaranteed prices, which encourages farmers to grow water-intensive crops.
@@ -104 +95 @@
-\kicker{Air · the plains' smoke}
+\kicker{Air · the plains below the mountains}
@@ -109,19 +100,3 @@
-Each winter, smoke from coal plants, brick kilns, traffic and burning crop stubble fills the plains from Lahore to Dhaka, held against the Himalaya by cold, still air. Soot that settles on snow darkens it and speeds melting.
-
-\slide{figure}{fig_snowleopard.png}
-\kicker{Wildlife · the snow leopard}
-\title{Snow leopard records and dams}
-\alt{Map of the Third Pole with snow leopard records from GBIF in green, clustered in Ladakh, Nepal, the Pamir, the Tian Shan and Qinghai, and dams in grey along the range's edges and southeastern valleys.}
-\source{GBIF occurrence records, 25 November 2026; Global Dam Watch v1.0}
-
-Only {{sl_n}} snow leopard records with coordinates exist in the open global database for the whole region: the cat is known from where people looked, not where it lives. ICIMOD finds 67% of the region's ecoregions, the distinct kinds of natural landscape, and 39% of its four biodiversity hotspots outside protected areas.
-
-Protected areas that exclude herders can work against the communities who share the cat's range; community conservancies pay herders for losses instead.
-
-\slide{figure}{fig_astore.png}
-\kicker{Roads · cut into slopes}
-\title{Hazards along the Astore road}
-\alt{Map of the Astore valley road in Gilgit-Baltistan coloured by combined hazard from rockfall, landslides, river erosion, side-stream floods and glacial lake floods, worst in the gorge between the Karakoram Highway and Astore.}
-\source{Copernicus GLO-30 elevation, open hazard layers; our analysis}
-
-Roads for trade, tourism and dams are cut into slopes steeper than 35° and across active faults. On the Astore road the worst stretch lies in the gorge below Astore; landslides close it every monsoon.
+Each district is coloured by its average concentration of fine particles (PM2.5) in 2022, weighted by where people live. The highest levels lie along the plains from Lahore through Delhi to Patna and Dhaka. In winter, smoke from coal power plants, brick kilns, vehicles and burning crop stubble collects under a layer of cold air that the Himalaya keep from moving, and in November 2024 the Punjab government closed schools in Lahore for this reason.
+
+Soot from this smoke that settles on snow and glaciers darkens their surface, so they absorb more sunlight and melt faster.
@@ -132 +107 @@
-\alt{Shaded relief map of the Third Pole from the Amu Darya to the Brahmaputra with 21 numbered circles: red for disasters, blue for people's struggles and gold for big projects. The numbers are explained on the next two slides.}
+\alt{Shaded relief map of the Third Pole from the Amu Darya to the Brahmaputra with 21 numbered circles: red for disasters, blue for people's struggles and gold for big projects. The numbers are explained on the next three slides.}
@@ -135,3 +110,3 @@
-Each numbered circle is an event: red for a disaster, blue for a struggle over land, water or rule, gold for a big project changing a river or a mountain. Lines join circles moved apart for clarity to their true place.
-
-The next two slides say what happened at each.
+Each numbered circle marks an event: red circles are disasters, blue circles are struggles by local people over land, water or self-government, and gold circles are large projects that change a river or a mountain. Where circles would overlap, they have been moved apart, and a thin line connects each one to its true location.
+
+The next three slides list what happened at each numbered place.
@@ -163 +138 @@
-\kicker{The key · struggles and projects}
+\kicker{The key · struggles}
@@ -165 +140 @@
-\alt{Key to the map: people's struggles 10 to 17 and big projects 18 to 21, each with place, year and what happened.}
+\alt{Key to the map: people's struggles 10 to 17, each with place, year and what happened.}
@@ -196,10 +170,0 @@
-\slide{figure}{fig_science_military.png}
-\kicker{Who watches the mountains}
-\title{Military and research sites on open maps}
-\alt{Shaded relief map of the Third Pole with small red dots for military land recorded on open maps, dense along borders and in Kashmir, and green triangles for research and conservation sites.}
-\source{Overture Maps, November 2026, from OpenStreetMap and other open sources}
-
-Red dots are military land recorded on open maps; green triangles are research and conservation sites. Inside the high mountains, {{mil_tp}} military sites are mapped against {{sci_tp}} research sites.
-
-Open maps record what volunteers and companies chose to map, so neither count is complete. Among the science sites are ICIMOD in Kathmandu, the Pyramid station near Everest and the Indian observatory at Hanle.
-
@@ -207 +172 @@
-\kicker{Causes · what we can link}
+\kicker{Causes · what the evidence supports}
@@ -209 +174 @@
-\alt{Chart of ten Third Pole problems against three drivers, global emissions, regional emissions and land use, and local extraction and policy, with the strength of published attribution: glacier and snow loss strongly tied to global emissions, groundwater depletion, landslides on roads and city sinking strongly tied to local extraction, and smog to regional emissions.}
+\alt{Chart of ten Third Pole problems against three causes, global emissions, regional emissions and land use, and local extraction and policy, with the strength of published evidence for each; problems we measured ourselves in bold.}
@@ -212,4 +177,6 @@
-Glacier and snow loss trace to the world's cumulative emissions: since 1850 the United States emitted about 20% of all carbon dioxide, India about 3%. Groundwater loss, sinking cities, landslides on new roads and the dam boom trace to decisions made here: what is grown, what is built, who profits.
-
-\slide{text}{}
-\kicker{Proposals · water, land, rivers}
+Each row is a problem, and each column a possible cause; the colour shows how strongly published research links the two, and the problems in bold are those we measured ourselves. The loss of glaciers and snow is driven mainly by the carbon dioxide the world has emitted since industrialisation, of which the United States produced about 20% and India about 3% between 1850 and 2021.
+
+Groundwater loss, the sinking of Karachi and Lahore, landslides along newly cut roads and the building of dams are caused mainly by decisions taken within the region about which crops are grown, what is built, and who profits from it.
+
+\slide{text}{}
+\kicker{Proposals · water, land and rivers}
@@ -217,8 +184,8 @@
-\alt{Text slide of proposals: share river and early-warning data across borders, restore the Indus Waters Treaty, stop new dams in outburst-flood paths, public support to move Punjab off water-hungry rice, community land rights for herders, and phase out coal and crop burning with public machines.}
-
-Share river flow, glacier and early-warning data across every border, and restore the Indus Waters Treaty that India has held in abeyance since April 2025. Stop new dams and tunnels in outburst-flood paths, and give valley communities the right to refuse.
-
-Pay farmers in Punjab and Haryana to grow pulses and millets instead of export rice, with guaranteed public purchase. Give herders title to their pastures. Close coal plants and give villages public machines so stubble need not be burnt.
-
-\slide{text}{}
-\kicker{Proposals · solidarity}
+\alt{Text slide of proposals: share river and early-warning data across borders, restore the Indus Waters Treaty, stop new dams in outburst-flood paths, public support to move Punjab off water-intensive rice, land rights for herders, and phasing out coal and crop burning.}
+
+Governments should share river-flow, glacier and early-warning data across every border, and India and Pakistan should restore the Indus Waters Treaty, which India has held in abeyance since April 2025. No new dam or tunnel should be built in the path of a known glacial lake, and valley communities should have a legal right to refuse such projects.
+
+Farmers in Punjab and Haryana should be paid, with guaranteed public purchase, to grow pulses and millets instead of rice for export. Herders should hold legal title to their pastures, coal power plants should be closed, and villages should be given publicly owned machines so that crop stubble no longer needs to be burnt.
+
+\slide{text}{}
+\kicker{Proposals · finance and cooperation}
@@ -226,5 +193,5 @@
-\alt{Text slide on regional solidarity: climate finance as grants and debt cancellation, not loans or carbon offsets; demilitarising Siachen; and alliances between mountain communities, tenant farmers, workers and city movements across borders.}
-
-Climate finance as grants and debt cancellation, not loans or carbon offsets that let polluters keep polluting. Withdraw the armies from the Siachen glacier.
-
-Link the movements that already exist: Okara's tenants, Sindh's farmers against the Cholistan canals, Ladakh's protesters, Joshimath's residents and the displaced of Attabad and Diamer-Bhasha, with workers and city movements across the borders that divide them.
+\alt{Text slide on regional proposals: climate finance as grants and debt cancellation, withdrawal of armies from the Siachen glacier, and alliances between mountain communities, tenant farmers, workers and city movements across borders.}
+
+Climate finance should be paid as grants and through the cancellation of debt, not as loans or through carbon offsets that allow polluters to continue polluting. The armies of India and Pakistan should withdraw from the Siachen glacier, which they have occupied since 1984.
+
+The movements already active in the region, among them the tenant farmers of Okara, the Sindh farmers who opposed the Cholistan canals, the protesters of Ladakh, the residents of Joshimath and the people displaced at Attabad and Diamer-Bhasha, can build alliances with workers and city movements across the national borders that separate them.
@@ -235,3 +202,3 @@
-\alt{Text slide listing sources: MODIS, GRACE, Hi-MAG, the GLOF database, Obu permafrost, Global Dam Watch, GBIF, ICIMOD's HI-WISE assessment and snow update, and news and scientific reports of events.}
-
-Snow, groundwater, air and the Astore road are our analyses of MODIS, GRACE, satellite PM2.5 and Copernicus elevation. Lakes from Hi-MAG; floods from the GLOF database v4.2; dams from Global Dam Watch v1.0, which misses dams built or planned since 2020; snow leopards from GBIF. ICIMOD's HI-WISE assessment (2023), Snow Update (2026) and COP31 statements. Events from news and scientific reports.
+\alt{Text slide listing sources: MODIS, GRACE, satellite PM2.5, the Hi-MAG lake inventory, the GLOF database, Global Dam Watch, ICIMOD's HI-WISE assessment and snow update, and news and scientific reports of events.}
+
+The analyses of snow, groundwater and air pollution are our own, using MODIS, GRACE and satellite-based PM2.5 data. Glacial lakes are taken from the Hi-MAG inventory, outburst floods from the GLOF database version 4.2, and dams from Global Dam Watch version 1.0, which does not include dams built or planned after about 2020. Regional figures come from ICIMOD's HI-WISE assessment (2023) and its snow update (2026), and events from news and scientific reports.
```

## 2026-11-25 19:25:12

```diff
--- before
+++ after
@@ -53,0 +54,10 @@
+\slide{figure}{fig_langtang.png}
+\kicker{The 2026 flood · Rasuwa, Nepal}
+\title{New bare ground after the August 2026 flood}
+\alt{Two Sentinel-2 satellite images of northern Rasuwa district, Nepal, and the adjoining part of Tibet, in autumn 2025 and autumn 2026, with Rasuwagadhi, Syabrubesi, Dhunche, Langtang village and Kyanjin Gompa labelled. In the 2026 image, red marks new bare ground: a source area just north-east of the Rasuwagadhi border crossing, on the Tibetan side, and a continuous strip along the Bhote Koshi river south through Rasuwagadhi and Syabrubesi towards Dhunche. The Langtang valley to the east shows no comparable change.}
+\source{Sentinel-2, October–November 2025 and September–November 2026, 10 m; our analysis}
+
+The two images show the same area in autumn 2025 and autumn 2026, and the red pixels in the second image are places where vegetation or dark ground became bright, bare sediment or rock, with snow and ice excluded. In total, {{langtang_change_ha}} hectares changed in this way. The changes begin in a source area just across the border in Tibet, north-east of the Rasuwagadhi crossing, and follow the Bhote Koshi river south through Syabrubesi towards Dhunche.
+
+The Langtang valley, where some early reports placed the collapse, shows no comparable change in these images. The United Nations had confirmed 903 deaths by late August 2026, with more than 4,200 people missing.
+
@@ -129 +139 @@
-6 [d] Langtang, 2026: Glacier and landslide; 903+ dead, thousands missing
+6 [d] Rasuwa, 2026: Flood from Tibet down the Bhote Koshi; 903+ dead
```

## 2026-11-25 20:02:42

```diff
--- before
+++ after
@@ -107,6 +107,6 @@
-\alt{Map of South Asia's districts coloured by fine particle pollution, highest across the Indo-Gangetic Plain from Lahore to Delhi to Patna and Dhaka, below the Himalayan wall.}
-\source{Satellite-based PM2.5 estimates; our analysis}
-
-Each district is coloured by its average concentration of fine particles (PM2.5) in 2022, weighted by where people live. The highest levels lie along the plains from Lahore through Delhi to Patna and Dhaka. In winter, smoke from coal power plants, brick kilns, vehicles and burning crop stubble collects under a layer of cold air that the Himalaya keep from moving, and in November 2024 the Punjab government closed schools in Lahore for this reason.
-
-Soot from this smoke that settles on snow and glaciers darkens their surface, so they absorb more sunlight and melt faster.
+\alt{Map of South Asia at about 1-kilometre resolution coloured by average fine-particle pollution (PM2.5) from November to February: the darkest band, above 125 micrograms per cubic metre, runs from Lahore through Delhi, Lucknow and Patna to Kolkata and Dhaka, with hotspots at Peshawar and Kabul, while the Tibetan Plateau and the high mountains stay below 15.}
+\source{van Donkelaar et al. V6.GL.02 monthly PM2.5, about 1 km, November–February 2017–2022; our analysis}
+
+Each cell on the map, about one kilometre across, is coloured by its average concentration of fine particles (PM2.5) from November to February, averaged over the winters from 2017–18 to 2022. The darkest band, more than 125 micrograms per cubic metre, which is 25 times the World Health Organization's guideline of 5, runs along the plains from Lahore through Delhi, Lucknow and Patna to Kolkata and Dhaka.
+
+In winter, smoke from coal power plants, brick kilns, vehicles and burning crop stubble collects under a layer of cold, still air that the Himalaya hold in place, and in November 2024 the Punjab government closed schools in Lahore for this reason. Soot from this smoke that settles on snow and glaciers darkens their surface, so they absorb more sunlight and melt faster.
```

## 2026-11-25 20:03:44

```diff
--- before
+++ after
@@ -60,3 +60 @@
-The two images show the same area in autumn 2025 and autumn 2026, and the red pixels in the second image are places where vegetation or dark ground became bright, bare sediment or rock, with snow and ice excluded. In total, {{langtang_change_ha}} hectares changed in this way. The changes begin in a source area just across the border in Tibet, north-east of the Rasuwagadhi crossing, and follow the Bhote Koshi river south through Syabrubesi towards Dhunche.
-
-The Langtang valley, where some early reports placed the collapse, shows no comparable change in these images. The United Nations had confirmed 903 deaths by late August 2026, with more than 4,200 people missing.
+The two images show the same area in autumn 2025 and autumn 2026, and the red pixels in the second image are places where vegetation or dark ground became bright, bare sediment or rock, with snow and ice excluded. In total, {{langtang_change_ha}} hectares changed in this way. The changes begin in a source area just across the border in Tibet, north-east of the Rasuwagadhi crossing, and follow the Bhote Koshi river south through Syabrubesi towards Dhunche. The Langtang valley, where some early reports placed the collapse, shows no comparable change. The United Nations had confirmed 903 deaths by late August 2026, with more than 4,200 people missing.
@@ -112 +110,8 @@
-In winter, smoke from coal power plants, brick kilns, vehicles and burning crop stubble collects under a layer of cold, still air that the Himalaya hold in place, and in November 2024 the Punjab government closed schools in Lahore for this reason. Soot from this smoke that settles on snow and glaciers darkens their surface, so they absorb more sunlight and melt faster.
+\slide{text}{}
+\kicker{Air · why the smog stays}
+\title{Why winter smog collects below the mountains}
+\alt{Text slide explaining that winter smoke from coal plants, brick kilns, vehicles and crop burning is trapped under cold air held by the Himalaya, that Lahore's schools closed in November 2024, and that soot darkens snow and speeds melting.}
+
+In winter, the ground on the plains cools quickly at night, and the air touching it becomes colder than the air above. This layer of cold, still air, which the Himalaya prevent from moving north, traps the smoke from coal power plants, brick kilns, vehicles and burning crop stubble close to the ground. In November 2024 the Punjab government closed schools in Lahore because of the smog.
+
+Some of the soot in this smoke is carried up and settles on snow and glaciers. A darker surface absorbs more sunlight, so snow and ice coated with soot melt faster than clean snow.
```

## 2026-11-25 20:10:29

```diff
--- before
+++ after
@@ -95,6 +95,6 @@
-\alt{Map of the Indus, Ganges and Brahmaputra plains coloured by the change in groundwater storage measured by the GRACE satellites: strong losses under Indian Punjab, Haryana, Rajasthan, Uttar Pradesh and Afghanistan, and a small gain in Tibet.}
-\source{GRACE and GRACE-FO, 2002–2025, our analysis}
-
-The GRACE satellites measure the mass of water stored underground by detecting small changes in the Earth's gravity. The map shows the average yearly change from 2002 to 2025 for each region, in centimetres of water. Nine regions lost groundwater by more than the measurement uncertainty, together about 28 cubic kilometres a year, and the fastest loss, 3.4 centimetres a year, is under Indian Punjab, Haryana and Delhi.
-
-This loss is caused by pumping rather than by changes in rainfall: electricity for tube wells is free or heavily subsidised, and the state buys rice and wheat at guaranteed prices, which encourages farmers to grow water-intensive crops.
+\alt{Map of South Asia coloured by the yearly change in groundwater from 2002 to 2025 on the GRACE satellite grid: the deepest loss, more than 4 centimetres of water a year, centred on Delhi, Haryana and Indian Punjab and reaching Lahore; further loss around Patna, in Bangladesh and in eastern Afghanistan; gains in central India; the high mountains greyed out.}
+\source{GRACE and GRACE-FO, 2002–2025, 0.5° grid; our analysis}
+
+The GRACE satellites measure the mass of water stored underground by detecting small changes in the Earth's gravity, and the map shows the average yearly change from 2002 to 2025 on their 0.5-degree grid, in centimetres of water. The satellites cannot separate features smaller than about 300 kilometres, so the edges between colours are approximate. The deepest loss, more than 4 centimetres a year, is centred on Delhi, Haryana and Indian Punjab and extends towards Lahore.
+
+This loss is caused by pumping rather than by changes in rainfall: electricity for tube wells is free or heavily subsidised, and the state buys rice and wheat at guaranteed prices, which encourages water-intensive crops. In the grey mountains, melting glaciers and growing lakes dominate the gravity signal, so groundwater cannot be measured there.
```

## 2026-11-25 20:10:47

```diff
--- before
+++ after
@@ -98,3 +98,3 @@
-The GRACE satellites measure the mass of water stored underground by detecting small changes in the Earth's gravity, and the map shows the average yearly change from 2002 to 2025 on their 0.5-degree grid, in centimetres of water. The satellites cannot separate features smaller than about 300 kilometres, so the edges between colours are approximate. The deepest loss, more than 4 centimetres a year, is centred on Delhi, Haryana and Indian Punjab and extends towards Lahore.
-
-This loss is caused by pumping rather than by changes in rainfall: electricity for tube wells is free or heavily subsidised, and the state buys rice and wheat at guaranteed prices, which encourages water-intensive crops. In the grey mountains, melting glaciers and growing lakes dominate the gravity signal, so groundwater cannot be measured there.
+The GRACE satellites weigh underground water through small changes in gravity; the map shows its yearly change from 2002 to 2025, in centimetres of water. They cannot separate features smaller than about 300 kilometres, so edges are approximate. The deepest loss, over 4 centimetres a year, is centred on Delhi, Haryana and Indian Punjab.
+
+The cause is pumping, encouraged by free electricity for tube wells and guaranteed prices for rice and wheat. In the grey mountains, glaciers and lakes dominate the signal, so groundwater is not shown.
```
