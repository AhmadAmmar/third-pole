
## 2026-11-22 04:16:52

first recorded version

## 2026-11-22 04:17:32

```diff
--- before
+++ after
@@ -18 +18 @@
-The haze that covers Lahore and Delhi each November is one part of a larger pattern. From Afghanistan to Bangladesh, satellites and ground monitors show where the air is worst, and the same few sources recur: coal power, burning crops and waste, traffic, industry and desert dust.
+The haze that covers Lahore and Delhi each November is one part of a larger pattern. From Afghanistan to Bangladesh, satellites and ground monitors show where the air is worst, and the same five sources recur: coal power, burning crops and waste, traffic, industry and desert dust.
@@ -36 +36 @@
-A lifetime at these levels shortens life by 3 years in a typical district and by more than 9 across much of the plain. The worst district is Zaranj in Afghanistan's Sistan basin, where dust lifted from dried lake beds keeps PM2.5 near {{zaranj_pm25}} micrograms and costs about {{zaranj_years}} years.
+A lifetime at these levels shortens life by 3 years in a typical district and by more than 9 in the most polluted districts of the plain. The worst district is Zaranj in Afghanistan's Sistan basin, where dust lifted from dried lake beds keeps PM2.5 near {{zaranj_pm25}} micrograms and costs about {{zaranj_years}} years.
@@ -44 +44 @@
-Of the {{n_no2_hot}} strongest nitrogen dioxide hotspots in the region, {{coal_no2}} sit within a few kilometres of a coal power plant, most in the coal belt of central and eastern India; the strongest is the 3,000-megawatt Rihand plant in Uttar Pradesh. Only 2 are cities: the gas from a large coal plant outweighs that of a city's traffic.
+Of the {{n_no2_hot}} strongest nitrogen dioxide hotspots in the region, {{coal_no2}} sit within 7 kilometres of a coal power plant, in the coal belt of central and eastern India; the strongest is the 3,000-megawatt Rihand plant in Uttar Pradesh. Only 2 are cities: the gas from a large coal plant outweighs that of a city's traffic.
@@ -52 +52 @@
-Sulphur dioxide comes almost only from burning coal and oil. {{coal_so2}} of the 30 strongest sulphur hotspots are at coal power plants, few of which run the scrubbers that India's 2015 emission rules required; {{unattr_so2}} more match no listed plant and are likely smelters, refineries and brick kilns.
+Sulphur dioxide comes almost only from burning coal and oil. {{coal_so2}} of the 30 strongest sulphur hotspots are at coal power plants; India's 2015 rules required them to fit sulphur scrubbers by 2017, a deadline since extended repeatedly; {{unattr_so2}} more match no listed plant and are likely smelters, refineries and brick kilns.
@@ -68 +68 @@
-Red marks particles that absorb ultraviolet light, mostly desert dust: over Sistan, Balochistan and the Thar. Dust is natural, but drying lakes, overgrazing and diverted rivers expose more of it; the Hamoun lakes of Sistan, now often dry, are a source of Zaranj's air.
+Red marks particles that absorb ultraviolet light, mostly desert dust: over Sistan, Balochistan and the Thar. Dust is natural, but drying lakes, overgrazing and diverted rivers expose more of it; the dried beds of Sistan's Hamoun lakes feed Zaranj's air.
@@ -73 +73 @@
-\alt{Map of OpenAQ PM2.5 sensors in South Asia: dense clusters in Indian and Pakistani cities, very few in Afghanistan, rural India, Myanmar and Sri Lanka.}
+\alt{Map of OpenAQ PM2.5 sensors in South Asia: dense clusters in Indian and Pakistani cities, two in Afghanistan and four in Sri Lanka, and gaps across rural India.}
```

## 2026-11-22 04:17:56

```diff
--- before
+++ after
@@ -36 +36 @@
-A lifetime at these levels shortens life by 3 years in a typical district and by more than 9 in the most polluted districts of the plain. The worst district is Zaranj in Afghanistan's Sistan basin, where dust lifted from dried lake beds keeps PM2.5 near {{zaranj_pm25}} micrograms and costs about {{zaranj_years}} years.
+A lifetime at these levels shortens life by 3 years in a typical district and by more than 9 in districts above 95 micrograms, in Delhi and along the plain. The worst district is Zaranj in Afghanistan's Sistan basin, where dust lifted from dried lake beds keeps PM2.5 near {{zaranj_pm25}} micrograms and costs about {{zaranj_years}} years.
```

## 2026-11-22 05:11:35

```diff
--- before
+++ after
@@ -25,2 +25,2 @@
-\alt{Map of South Asia's districts shaded by population-weighted PM2.5 in 2022, darkest across the Indo-Gangetic Plain from Pakistan's Punjab to Bangladesh and in Afghanistan's Sistan basin, lightest in the south of India and Sri Lanka.}
-\source{Population-weighted PM2.5 by district, {{pm25_year}}; satellite-derived estimates; geoBoundaries; south-asia-smog analysis}
+\alt{Map of South Asia's districts shaded by population-weighted PM2.5 in 2022, darkest across the Indo-Gangetic Plain from Pakistan's Punjab to Bangladesh and in Afghanistan's Sistan basin; southern India and Sri Lanka, cleaner, lie south of the map.}
+\source{Population-weighted PM2.5 by district, {{pm25_year}}; satellite-derived estimates; geoBoundaries; map north of 15° N; south-asia-smog analysis}
@@ -73 +73 @@
-\alt{Map of OpenAQ PM2.5 sensors in South Asia: dense clusters in Indian and Pakistani cities, two in Afghanistan and four in Sri Lanka, and gaps across rural India.}
+\alt{Map of OpenAQ PM2.5 sensors in South Asia: dense clusters in Indian and Pakistani cities, two in Afghanistan, and gaps across rural India and Pakistan.}
@@ -85 +85 @@
-Maps were made in QGIS from the south-asia-smog project; its code is open at github.com/AhmadAmmar.
+Maps show South Asia north of 15° N, where the worst air is, and were made from the same layers as the south-asia-smog QGIS project; its code is open at github.com/AhmadAmmar.
```

## 2026-11-25 17:48:49

```diff
--- before
+++ after
@@ -15 +15 @@
-\title{One region, one air}
+\title{Fine-particle pollution across South Asia}
@@ -32 +32 @@
-\title{Years of life lost}
+\title{Years of life lost to fine particles}
@@ -40 +40 @@
-\title{The hotspots are power plants}
+\title{Nitrogen dioxide hotspots at power plants}
@@ -48 +48 @@
-\title{Sulphur from coal}
+\title{Sulphur dioxide from coal plants}
@@ -56 +56 @@
-\title{Asthma from traffic and power}
+\title{Asthma linked to nitrogen dioxide}
@@ -64 +64 @@
-\title{Dust from the dry west}
+\title{Dust from the western deserts}
@@ -72 +72 @@
-\title{Where nobody measures}
+\title{Districts without air-quality monitors}
```

## 2026-11-25 18:50:51

```diff
--- before
+++ after
@@ -15,0 +16 @@
+\urdu{جنوبی ایشیا میں باریک ذرات کی آلودگی}
```
