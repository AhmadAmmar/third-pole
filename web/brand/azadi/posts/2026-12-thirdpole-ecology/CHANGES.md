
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
