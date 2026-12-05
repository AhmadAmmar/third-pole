
## 2026-12-05 04:14:43

first recorded version

## 2026-12-05 04:16:19

```diff
--- before
+++ after
@@ -46 +46 @@
-The Mann-Kendall test compares every year with every later year and counts how often the later value is higher. If greenness only varied at random, rises and falls would roughly cancel out. We used a version that corrects for runs of similar years, so a wet or dry spell is not taken for a trend. The Sen slope is the median of the change per year between all pairs of years, so one odd year cannot pull it far.
+The Mann-Kendall test compares every year with every later year and counts the share of pairs in which the later value is higher. If greenness only varied at random, rises and falls would roughly cancel out. We used a version that corrects for runs of similar years, so a wet or dry spell is not taken for a trend. The Sen slope is the median of the change per year between all pairs of years, so one odd year cannot pull it far.
@@ -56 +56 @@
-The lines show the average NDVI in each month from 2021 to 2025. The farmland more than 16 kilometres from the centre (green) has two peaks: wheat in February and March, rice in August and September. The city core within 8 kilometres of Mall Road (red) stays lower and flatter, and the Changa Manga plantation, 40 kilometres south-west of the city and used here as a comparison forest, varies less than the farmland.
+The lines show the average NDVI in each month from 2021 to 2025. The farmland more than 16 kilometres from the centre (green) has two peaks: wheat in February and March, rice in August and September. The city core (red) stays lower and flatter; the Changa Manga plantation (blue), a comparison forest 40 kilometres south-west, varies less.
@@ -58 +58 @@
-A study that compares a March image with a September image, or images from different crop stages in different years, measures the farming calendar as well as any loss or gain.
+A study comparing images from different crop stages measures the farming calendar as well as any change.
@@ -85 +85 @@
-Most published studies compare two to four dates. Each cell here is one such comparison: a start year between 1990 and 2000 against an end year between 2016 and 2026. Green cells show a gain in green area, red cells a loss, and the colour strength its size.
+The published studies we found compare two to four dates or periods. Each cell here is one such comparison: a start year between 1990 and 2000 against an end year between 2016 and 2026. Green cells show a gain in green area, red cells a loss, and the colour strength its size.
@@ -87 +87 @@
-With August to October images, {{pairsmonsoonInc}} of {{pairsmonsoonN}} comparisons show a gain of more than 25 square kilometres. With January to March images, {{pairswinterDec}} of {{pairsmonsoonN}} show a loss. Choosing the season of the images chooses the headline.
+With August to October images, {{pairsmonsoonInc}} of {{pairsmonsoonN}} comparisons show a gain of more than 25 square kilometres. With January to March images, {{pairswinterDec}} of {{pairsmonsoonN}} show a loss. Choosing the months of the images chooses the headline.
@@ -93 +93 @@
-\alt{Map of Lahore district coloured by how many of seven methods show more or less green. Red, less green, lies along the Ravi and on the edge of the built-up city and in the south-west; green, greener, covers the eastern and southern farmland.}
+\alt{Map of Lahore district coloured by the number of seven methods that show more or less green, net. Red, less green, lies along the Ravi and on the edge of the built-up city and in the south-west; green, greener, covers the eastern and southern farmland.}
@@ -114 +114 @@
-We ran {{nConfigs}} versions of the analysis, changing the season, threshold, sensor, area and map product. {{nInc}} found a real gain, {{nDec}} a real loss and {{nFlat}} no clear trend. Gains come from images of the rice season and from the outer farmland; losses come from images of the wheat season, from the city and its new housing areas, and from every cropland map, which show farmland shrinking (Dynamic World: {{dwCropOneSix}} to {{dwCropTwoSix}} square kilometres from 2016 to 2026).
+We ran {{nConfigs}} versions of the analysis, changing the months, threshold, sensor, area and map product. {{nInc}} found a real gain, {{nDec}} a real loss and {{nFlat}} no clear trend. Gains come from images of the rice season and from the outer farmland; losses come from images of the wheat season, from the city and its new housing areas, and from every cropland map, which show farmland shrinking (Dynamic World: {{dwCropOneSix}} to {{dwCropTwoSix}} square kilometres from 2016 to 2026).
```

## 2026-12-05 04:17:21

```diff
--- before
+++ after
@@ -77 +77 @@
-Maps at 30 metres miss street trees and small parks. WorldCover more than doubled between its 2020 and 2021 versions because its method changed, not because trees were planted. Only Dynamic World gives a yearly series: from {{dwTreeOneSix}} square kilometres in 2016 to {{dwTreeTwoSix}} in 2026, a rise that would appear without a real trend in {{dwTreeP}} of such series.
+WorldCover more than doubled between versions because its method changed. Only Dynamic World gives a yearly series: from {{dwTreeOneSix}} square kilometres in 2016 to {{dwTreeTwoSix}} in 2026, a rise that would appear without a real trend in {{dwTreeP}} of such series.
```
