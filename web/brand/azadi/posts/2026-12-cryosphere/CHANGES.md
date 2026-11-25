
## 2026-11-22 05:59:58

first recorded version

## 2026-11-22 06:00:33

```diff
--- before
+++ after
@@ -5,0 +6 @@
+% allow: high
@@ -8 +9 @@
-The Third Pole, the mountains and plateau from the Hindu Kush to Tibet, holds more ice than anywhere outside the polar regions, and it is changing. Lakes are forming where glaciers melt, outburst floods from them are recorded more each decade, the frozen ground of the plateau is warming, and snow is falling as rain more often. This post maps each, and says plainly where the evidence is strong and where it is not.
+The Third Pole, the mountains and plateau from the Hindu Kush to Tibet, holds more ice than anywhere outside the polar regions, and it is changing. Lakes are forming where glaciers melt, outburst floods from them are recorded more each decade, the frozen ground of the plateau is warming, and a smaller share of precipitation falls as snow. This post maps each, and says plainly where the evidence is strong and where it is not.
@@ -20 +21 @@
-Satellites now record how each is changing. Some signals are clear, others are not yet distinguishable from year-to-year variation.
+Satellites now record how each is changing. Lakes and permafrost show clear signals; snow cover does not yet stand out from its swings between years.
@@ -28 +29 @@
-Numbers are days of snow cover gained or lost per decade. Five ranges lose snow, from {{snow_tp}} days on the Tibetan Plateau to {{snow_ts}} in the Tian Shan, and the Karakoram gains {{snow_k}}. None of these changes is large enough to separate from the swings between years over 25 years: if snow cover had not changed, changes this size would still appear by chance in at least {{snow_pmin}} of such records.
+Numbers are days of snow cover a decade. Five ranges lose snow, from {{snow_tp}} days on the Tibetan Plateau to {{snow_ts}} in the Tian Shan; the Karakoram gains {{snow_k}}. None stands out from the swings between years: with no real change, trends this size would still appear in at least {{snow_pmin}} of such records.
@@ -36 +37 @@
-Each bar's black line is its 95% range; all cross zero. Meanwhile the warm season warms by {{warm_lo}} to {{warm_hi}} °C a decade across the ranges, and outside the Tibetan Plateau the share of precipitation falling as snow drops by {{snowfall_lo}} to {{snowfall_hi}} per cent a decade. Snow cover has so far held while its foundations, cold and snowfall, weaken.
+Each bar's black line is its 95% range; all cross zero. Meanwhile the warm season warms by {{warm_lo}} to {{warm_hi}} °C a decade across the ranges, and outside the Tibetan Plateau the share of precipitation falling as snow drops by {{snowfall_lo}} to {{snowfall_hi}} per cent a decade. Snow cover has held from 2001 to 2025 while its foundations, cold and snowfall, weaken.
@@ -52 +53 @@
-The database records {{glof_n}} outburst floods in the region since 1833, {{glof_2010}} of them since 2010, against {{glof_pre1990}} before 1990; better satellite detection explains part of that rise. The Karakoram records {{glof_k}}, inner Tibet {{glof_it}} and the western Tian Shan {{glof_wts}}; {{glof_pk}} were in Pakistan. Most burst from ice-dammed lakes, {{glof_ice}}, which form and fail again as glaciers surge.
+The database records {{glof_n}} outburst floods in the region since 1833, {{glof_2010}} of them since 2010, against {{glof_pre1990}} before 1990; better satellite detection explains part of that rise. The Karakoram records {{glof_k}}, inner Tibet {{glof_it}} and the western Tian Shan {{glof_wts}}; {{glof_pk}} were in Pakistan. {{glof_ice}} burst from lakes dammed by ice, which form and fail again as glaciers surge.
@@ -57 +58 @@
-\alt{Map of permafrost zones across the Third Pole: continuous permafrost in dark blue covering most of the Tibetan Plateau and high Tian Shan and Pamirs, with discontinuous, sporadic and isolated permafrost in lighter blues around its edges and along the Himalaya and Karakoram.}
+\alt{Map of permafrost zones across the Third Pole: continuous permafrost in dark blue across the central Tibetan Plateau, the upper Tian Shan and the Pamirs, with discontinuous, sporadic and isolated permafrost in lighter blues around its edges and along the Himalaya and Karakoram.}
@@ -67 +68 @@
-Most outburst floods cannot be prevented, but their harm can. Satellites can track every lake each year and flag the fastest-growing; sensors and sirens on the most dangerous ones give villages below minutes to an hour of warning. Engineers have lowered some lakes, such as Imja Tsho in Nepal, by cutting outlet channels.
+An outburst flood cannot always be prevented, but its harm can be reduced. Satellites can track every lake each year and flag the fastest-growing; sensors and sirens on the largest lakes below unstable slopes give villages minutes to an hour of warning. Engineers lowered Imja Tsho in Nepal in 2016 by cutting an outlet channel.
```

## 2026-11-22 06:01:37

```diff
--- before
+++ after
@@ -32 +32 @@
-\kicker{Snow · warmer and wetter}
+\kicker{Snow · warmer, less of it falling}
```

## 2026-11-22 06:11:36

```diff
--- before
+++ after
@@ -37,0 +38,10 @@
+
+\slide{figure}{fig_karakoram.png}
+\kicker{Ice · the Karakoram anomaly}
+\title{Is the Karakoram different?}
+\alt{Three bar charts comparing the six ranges: glacier loss per 50-kilometre cell, largest in the Himalaya and second in the Karakoram; snow-cover days, rising only in the Karakoram; and warm-season warming, among the fastest in the Karakoram and Pamirs. The Karakoram's bars are highlighted in gold.}
+\source{Hugonnet et al. (2021) glacier change 2000–2019 per 0.5° cell; uib-snow-cover snow and ERA5-Land, 2001–2025}
+
+Since the 2000s scientists have described a Karakoram anomaly: glaciers there thinning little or even growing while those of the Himalaya shrink. Our snow data point that way, the only range gaining snow days, but not beyond chance. Spread over each 50-kilometre cell, Karakoram ice loss, {{kk_glacier}} centimetres a year, ranks second, because the range holds so much ice, not because each glacier thins fast.
+
+Its summers warm {{kk_warm}} °C a decade, among the fastest, and its share of snowfall falls {{kk_snowfall}} per cent: the cool, snowy conditions said to sustain the anomaly are weakening.
```

## 2026-11-22 06:11:58

```diff
--- before
+++ after
@@ -45 +45 @@
-Since the 2000s scientists have described a Karakoram anomaly: glaciers there thinning little or even growing while those of the Himalaya shrink. Our snow data point that way, the only range gaining snow days, but not beyond chance. Spread over each 50-kilometre cell, Karakoram ice loss, {{kk_glacier}} centimetres a year, ranks second, because the range holds so much ice, not because each glacier thins fast.
+Since the 2000s scientists have described a Karakoram anomaly: glaciers thinning little or growing while the Himalaya's shrink. Our snow data point that way, the only range gaining snow days, but not beyond chance. Spread over each 50-kilometre cell, Karakoram ice loss, {{kk_glacier}} centimetres a year, ranks second because the range holds more ice, not because each glacier thins faster.
```

## 2026-11-22 06:12:18

```diff
--- before
+++ after
@@ -43 +43 @@
-\source{Hugonnet et al. (2021) glacier change 2000–2019 per 0.5° cell; uib-snow-cover snow and ERA5-Land, 2001–2025}
+\source{Hugonnet et al. (2021), 2000–2019, per 0.5° cell; uib-snow-cover, 2001–2025}
```

## 2026-11-25 17:50:26

```diff
--- before
+++ after
@@ -16 +16 @@
-\title{Where the ice is changing}
+\title{Where snow and ice are changing}
@@ -33 +33 @@
-\title{The snow holds, the warmth grows}
+\title{Steady snow cover, warming summers}
@@ -41 +41 @@
-\title{Is the Karakoram different?}
+\title{The Karakoram's slower glacier loss}
@@ -51 +51 @@
-\title{Lakes where ice used to be}
+\title{Glacial lakes, 2008 and 2017}
@@ -59 +59 @@
-\title{When a lake bursts}
+\title{Recorded glacial lake outburst floods}
@@ -67 +67 @@
-\title{The frozen plateau}
+\title{Where the ground stays frozen (permafrost)}
@@ -75 +75 @@
-\title{Watching the lakes, warning the valleys}
+\title{Lake monitoring and early warning}
```

## 2026-11-25 18:54:02

```diff
--- before
+++ after
@@ -16,0 +17 @@
+\urdu{برف اور گلیشیئر کہاں بدل رہے ہیں}
```
