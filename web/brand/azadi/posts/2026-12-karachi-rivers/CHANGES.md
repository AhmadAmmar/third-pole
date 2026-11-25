
## 2026-11-22 03:01:25

first recorded version

## 2026-11-22 03:02:02

```diff
--- before
+++ after
@@ -7 +7 @@
-Karachi is usually explained by its districts and its politics, rarely by its land. Two seasonal rivers, the Lyari and the Malir, run from the hills in the north-east to the sea in the south-west, and the city has sorted itself along them: industry and military land along their banks, wealthy suburbs on reclaimed land by the sea, informal settlements in their floodplains, and sewage flowing down them to the fishing villages at their mouths. This post teaches how to read that map, and what it says about who the city works for.
+News about Karachi explains it by its districts and its politics, rarely by its land. Two seasonal rivers, the Lyari and the Malir, run from the hills in the north-east to the sea in the south-west, and the city has sorted itself along them: industry and military land along their banks, wealthy suburbs on reclaimed land by the sea, informal settlements in their floodplains, and sewage flowing down them to the fishing villages at their mouths. This post teaches how to read that map, and what it says about who the city works for.
@@ -17 +17 @@
-Most maps of Karachi show its districts. This one shows its land: two rivers that are dry for most of the year, the Lyari and the Malir, run from the hills in the north-east to the Arabian Sea in the south-west, and almost everything about who lives where follows from them.
+Official maps of Karachi show its districts. This one shows its land: two rivers that are dry outside the July to September monsoon, the Lyari and the Malir, run from the hills in the north-east to the Arabian Sea in the south-west, and almost everything about who lives where follows from them.
@@ -36 +36 @@
-So Saddar, at about E 309 and N 2,747, is 2,747 kilometres north of the equator. Moving one grid square right takes you 10 kilometres east; moving one square up takes you 10 kilometres north, inland and upstream.
+So Saddar, at about E 301 and N 2,750, is 2,750 kilometres north of the equator. Moving one grid square right takes you 10 kilometres east; moving one square up takes you 10 kilometres north, inland and upstream.
@@ -52 +52 @@
-Industry was laid out along the rivers so that factories could draw water and discharge waste: SITE on the Lyari since the 1940s, and Korangi on the Malir. Workers settled close by, often in the floodplains and along the storm drains, the cheapest land near work and the first to flood.
+Industry was laid out along the rivers so that factories could draw water and discharge waste: SITE on the Lyari since the 1940s, and Korangi on the Malir. Workers settled close by, including in the floodplains and along the storm drains, the cheapest land near work and the first to flood.
```

## 2026-11-22 04:09:25

```diff
--- before
+++ after
@@ -28,0 +29,29 @@
+\slide{figure}{fig_history.png}
+\kicker{History · growth from the river mouth}
+\title{How the city grew}
+\alt{Map of Karachi coloured by when each area was first built: dark red by 1975 around the port, Saddar, Lyari and along both rivers; lighter shades for 1975 to 2020 spreading north to North Karachi and Orangi and east to Korangi and Malir; blue lines show natural streams.}
+\source{GHSL built-up surface 1975–2020 (JRC R2023A); streams from Copernicus GLO-30 terrain, D8 flow; azadi.asia}
+
+Karachi began at the mouth of the Lyari, where the port is. Partition in 1947 brought refugees who more than doubled the city, from about 0.4 million in the 1941 census to 1.1 million in 1951, and they settled where work was: the port, the old city and the industrial estate of SITE on the Lyari, laid out in 1947. Korangi and Landhi followed on the Malir from the 1960s, with workers' housing beside them.
+
+By 1975 the built city covered {{city_km2_1975}} square kilometres, dark red; by 2020, {{city_km2_2020}}, spreading north and east along the roads and the rivers that the factories had followed.
+
+\slide{figure}{fig_choked.png}
+\kicker{Streams · under the city}
+\title{The streams we built over}
+\alt{Zoomed map of central Karachi from Orangi and Sohrab Goth to Lyari and Machar Colony. Natural stream channels traced from the terrain are blue where still open and red where buildings now cover them, through Orangi, Nazimabad, Liaquatabad, Gulshan-e-Iqbal and Jamshed.}
+\source{Stream channels from Copernicus GLO-30 terrain (D8 flow, draining over 2 km²); GHSL built-up 1975–2020; OpenStreetMap}
+
+Rain used to drain down hundreds of small streams to the Lyari and Malir. Traced from the shape of the land, about {{stream_built_km_1975}} kilometres of those channels lay under buildings in 1975 and {{stream_built_km_2020}} by 2020, red on the map: in Orangi, Nazimabad, Liaquatabad and Gulshan-e-Iqbal, streams now run under streets and homes.
+
+The channels that survived became the nullahs, Gujjar, Orangi and Mehmoodabad among them, narrowed and filled with sewage and waste. When heavy rain comes, the water still follows the old streams, and floods the streets built over them.
+
+\slide{text}{}
+\kicker{Streams · what is still visible}
+\title{Reading the old streams today}
+\alt{Text slide explaining how to see Karachi's buried streams today: in the line of the nullahs, in streets that flood first, in the names of old villages called goths, and in the dry beds of the Lyari and Malir.}
+
+The old drainage is still visible to anyone who knows where to look. The nullahs follow it, so a nullah near your street is a stream that was once open. The streets that flood first in the monsoon are usually built on a buried channel; on the map, check whether your block sits on a red line.
+
+Village names keep the memory too: goths such as Sohrab Goth and Allah Buksh Goth were farming villages on the stream banks before the city reached them. The dry beds of the Lyari and Malir still carry the whole city's storm water to the sea, so what is built in them decides who floods.
+
@@ -46,0 +76,18 @@
+\slide{figure}{fig_water_lyari.png}
+\kicker{Water · at the Lyari mouth}
+\title{The harbour beside Machar Colony}
+\alt{Zoomed map of Karachi harbour from Machar Colony and Lyari to Manora and Old Clifton, showing water turbidity from Sentinel-2: lighter, murkier water in the inner harbour and backwaters near Machar Colony, clearer blue water toward the open sea.}
+\source{Sentinel-2 L2A median, November 2024 to February 2025; turbidity index NDTI; OpenStreetMap places}
+
+The Lyari enters the harbour beside Machar Colony, a fishing settlement, carrying sewage and waste from Orangi, SITE and the old city. The inner harbour and its backwaters, lighter on the map, hold more suspended matter than the open sea beyond Manora, darker blue.
+
+The index measures how murky water is, not what is in it, so this map shows where to sample, not a chemical result.
+
+\slide{figure}{fig_water_korangi.png}
+\kicker{Water · Korangi Creek}
+\title{Korangi Creek and the fishing villages}
+\alt{Zoomed map of Korangi Creek from Bhittai Colony to Ibrahim Hyderi and Rehri Goth, showing water turbidity from Sentinel-2 across the creek channels and mangrove waters south of Korangi and Landhi.}
+\source{Sentinel-2 L2A median, November 2024 to February 2025; turbidity index NDTI; OpenStreetMap places}
+
+The Malir River and the drains of the Korangi and Landhi industrial areas reach the sea through Korangi Creek, past the fishing villages of Ibrahim Hyderi and Rehri Goth. The creeks between the mangroves are where fish breed, so what flows down them reaches the boats and the markets of the whole city.
+
```

## 2026-11-22 04:10:54

```diff
--- before
+++ after
@@ -35 +35 @@
-Karachi began at the mouth of the Lyari, where the port is. Partition in 1947 brought refugees who more than doubled the city, from about 0.4 million in the 1941 census to 1.1 million in 1951, and they settled where work was: the port, the old city and the industrial estate of SITE on the Lyari, laid out in 1947. Korangi and Landhi followed on the Malir from the 1960s, with workers' housing beside them.
+Karachi began at the Lyari's mouth, where the port is. Partition in 1947 brought refugees who raised the city from about 0.4 million in 1941 to 1.1 million in 1951; they settled near work: the port, the old city and SITE on the Lyari. Korangi and Landhi followed on the Malir in the 1960s, with workers' housing beside them.
@@ -37 +37 @@
-By 1975 the built city covered {{city_km2_1975}} square kilometres, dark red; by 2020, {{city_km2_2020}}, spreading north and east along the roads and the rivers that the factories had followed.
+The built city covered {{city_km2_1975}} square kilometres by 1975, dark red, and {{city_km2_2020}} by 2020, spreading along roads and rivers.
@@ -45 +45 @@
-Rain used to drain down hundreds of small streams to the Lyari and Malir. Traced from the shape of the land, about {{stream_built_km_1975}} kilometres of those channels lay under buildings in 1975 and {{stream_built_km_2020}} by 2020, red on the map: in Orangi, Nazimabad, Liaquatabad and Gulshan-e-Iqbal, streams now run under streets and homes.
+Rain once drained down small streams to the Lyari and Malir. Traced from the land's shape, {{stream_built_km_1975}} kilometres of them lay under buildings in 1975 and {{stream_built_km_2020}} by 2020, red: in Orangi, Nazimabad, Liaquatabad and Gulshan-e-Iqbal they run under streets and homes.
@@ -47 +47 @@
-The channels that survived became the nullahs, Gujjar, Orangi and Mehmoodabad among them, narrowed and filled with sewage and waste. When heavy rain comes, the water still follows the old streams, and floods the streets built over them.
+The survivors became nullahs such as Gujjar and Orangi, narrowed and filled with waste. Heavy rain still follows the old streams and floods what is built on them.
@@ -54 +54 @@
-The old drainage is still visible to anyone who knows where to look. The nullahs follow it, so a nullah near your street is a stream that was once open. The streets that flood first in the monsoon are usually built on a buried channel; on the map, check whether your block sits on a red line.
+The old drainage is still visible to anyone who knows where to look. The nullahs follow it, so a nullah near your street is a stream that was once open. A street that floods first in the monsoon may sit on a buried channel; on the map, check whether your block sits on a red line.
@@ -82 +82 @@
-The Lyari enters the harbour beside Machar Colony, a fishing settlement, carrying sewage and waste from Orangi, SITE and the old city. The inner harbour and its backwaters, lighter on the map, hold more suspended matter than the open sea beyond Manora, darker blue.
+The Lyari enters the harbour beside Machar Colony, a fishing settlement, carrying sewage from Orangi, SITE and the old city. The inner harbour, lighter, is murkier than the open sea beyond Manora.
@@ -84 +84 @@
-The index measures how murky water is, not what is in it, so this map shows where to sample, not a chemical result.
+The index measures murkiness, not what is in the water, so it shows where to sample, not a chemical result.
```

## 2026-11-22 04:11:22

```diff
--- before
+++ after
@@ -78 +78 @@
-\title{The harbour beside Machar Colony}
+\title{Machar Colony's harbour}
```

## 2026-11-22 04:12:02

```diff
--- before
+++ after
@@ -108 +108 @@
-Rivers, industrial land and military land are from OpenStreetMap, measured on the UTM zone 42 North grid in which the map is drawn. Water supply and sewage figures are from the Sindh government and the Karachi Water and Sewerage Corporation, as reported by Dawn and Express Tribune in 2025 and 2026. Wind direction is the south-westerly sea breeze of Karachi's afternoons from March to October.
+Rivers, industrial land and military land are from OpenStreetMap, measured on the UTM zone 42 North grid in which the map is drawn. Water supply and sewage figures are from the Sindh government and the Karachi Water and Sewerage Corporation, as reported by Dawn and Express Tribune in 2025 and 2026. Built-up area by year is GHSL R2023A (1975–2020); streams are traced from Copernicus GLO-30 terrain; water turbidity is Sentinel-2; population in 1941 and 1951 is from those censuses. Wind direction is the south-westerly sea breeze of Karachi's afternoons from March to October.
```

## 2026-11-22 04:36:53

```diff
--- before
+++ after
@@ -42 +42 @@
-\alt{Zoomed map of central Karachi from Orangi and Sohrab Goth to Lyari and Machar Colony. Natural stream channels traced from the terrain are blue where still open and red where buildings now cover them, through Orangi, Nazimabad, Liaquatabad, Gulshan-e-Iqbal and Jamshed.}
+\alt{Zoomed map of central Karachi from Orangi and Sohrab Goth to Lyari and Machar Colony. Natural stream channels traced from the terrain are blue where still open and red where buildings now cover them, through Orangi, Nazimabad, Liaquatabad, Gulshan-e-Iqbal and Jamshed Quarters.}
```

## 2026-11-22 05:20:55

```diff
--- before
+++ after
@@ -54 +54 @@
-The old drainage is still visible to anyone who knows where to look. The nullahs follow it, so a nullah near your street is a stream that was once open. A street that floods first in the monsoon may sit on a buried channel; on the map, check whether your block sits on a red line.
+The old drainage is still visible to anyone who knows where to look. The nullahs follow it, so a nullah near your street is a stream that was once open. Floods follow the land's shape: of 23 places reported flooded in 2020 and 2025, 17 sit on ground lower than around them, so a street lower than its neighbours floods first.
```

## 2026-11-25 17:52:56

```diff
--- before
+++ after
@@ -14 +14 @@
-\title{A city sorted by two rivers}
+\title{Karachi's Lyari and Malir river basins}
@@ -23 +23 @@
-\title{Upstream and downstream}
+\title{Upstream and downstream districts}
@@ -41 +41 @@
-\title{The streams we built over}
+\title{Streams built over by the city}
@@ -51 +51 @@
-\title{Reading the old streams today}
+\title{Old streams and today's nullahs}
@@ -56 +56 @@
-Village names keep the memory too: goths such as Sohrab Goth and Allah Buksh Goth were farming villages on the stream banks before the city reached them. The dry beds of the Lyari and Malir still carry the whole city's storm water to the sea, so what is built in them decides who floods.
+Village names also record the old streams: goths such as Sohrab Goth and Allah Buksh Goth were farming villages on the stream banks before the city reached them. The dry beds of the Lyari and Malir still carry the whole city's storm water to the sea, so what is built in them decides who floods.
@@ -69 +69 @@
-\title{Water flows in from the edges, waste flows down to the poor}
+\title{Water sources and waste destinations by district}
@@ -96 +96 @@
-\title{Industry on the banks, wealth on the coast}
+\title{Industry along the rivers, wealthy areas on the coast}
```

## 2026-11-25 19:00:56

```diff
--- before
+++ after
@@ -14,0 +15 @@
+\urdu{کراچی کے لیاری اور ملیر دریاؤں کے طاس}
```
