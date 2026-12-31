# `wrapped_2025_page.dart`

<small>`pages/settings/wrapped_2025_page.dart` (dart) · [source](https://github.com/Thothcraft/thothcraft-apps/blob/main/app/lib/pages/settings/wrapped_2025_page.dart)</small>

## class `WrappedColors`

## class `Wrapped2025Page extends StatefulWidget`

## class `_Wrapped2025PageState extends State<Wrapped2025Page>`

### `initState()`

### `dispose()`

### `_onPageChanged()`

### `_trackCardView(int page)`

### `_loadWrappedStatus()`

### `setState(()`

### `_startPolling()`

### `_generateWrapped()`

### `_shareTemplate(Widget template, String filename)`

Share a template by rendering it offstage, capturing, and sharing

### `_shareYearInNumbers()`

### `_shareCategoryChart()`

### `_shareActions()`

### `_shareMemorableDays()`

### `_shareBestMoments()`

### `_shareMyBuddies()`

### `_shareObsessions()`

### `_shareMovieRecs()`

### `_shareStruggle()`

### `_sharePersonalWin()`

### `_shareTopPhrases()`

### `_shareFinalCollage()`

### `build(BuildContext context)`

### `_buildContent()`

### `_buildGenerateScreen()`

### `_buildProcessingScreen()`

### `_buildErrorScreen()`

### `_buildWrappedCards()`

### `_buildProgressDots(Color activeColor, Color inactiveColor)`

### `_buildCardsList()`

### `_buildIntroCard()`

### `_calculatePercentile(int convos)`

### `_buildYearInNumbersCard()`

### `_buildTopCategoryCard()`

### `_formatCategory(String category)`

### `_capitalizeWords(String text)`

### `_buildActionsCard()`

### `_buildMemorableDaysCard()`

### `_buildBestMomentsCard()`

### `_buildMyBuddiesCard()`

### `_buildObsessionsCard()`

### `_buildMovieRecsCard()`

### `_buildStruggleCard()`

### `_buildPersonalWinCard()`

### `_buildTopPhrasesCard()`

### `_buildSummaryCollageCard()`

## class `_YearInNumbersAnimated extends StatefulWidget`

## class `_YearInNumbersAnimatedState extends State<_YearInNumbersAnimated> with TickerProviderStateMixin`

### `initState()`

### `_onMinutesTick()`

### `_onConvosTick()`

### `_onDaysTick()`

### `_startAnimation()`

### `didUpdateWidget(_YearInNumbersAnimated oldWidget)`

### `dispose()`

### `build(BuildContext context)`

## class `_AnimatedShareButton extends StatefulWidget`

## class `_AnimatedShareButtonState extends State<_AnimatedShareButton> with SingleTickerProviderStateMixin`

### `initState()`

### `didUpdateWidget(_AnimatedShareButton oldWidget)`

### `dispose()`

### `build(BuildContext context)`

## class `_CircularProgressPainter extends CustomPainter`

### `paint(Canvas canvas, Size size)`

### `shouldRepaint(_CircularProgressPainter oldDelegate)`

## class `_CategoryChartAnimated extends StatefulWidget`

## class `_CategoryChartAnimatedState extends State<_CategoryChartAnimated> with TickerProviderStateMixin`

### `initState()`

### `_startAnimation()`

### `didUpdateWidget(_CategoryChartAnimated oldWidget)`

### `dispose()`

### `build(BuildContext context)`

## class `_ActionsAnimated extends StatefulWidget`

## class `_ActionsAnimatedState extends State<_ActionsAnimated> with TickerProviderStateMixin`

### `initState()`

### `_onTotalTick()`

### `_onCompletedTick()`

### `_startAnimation()`

### `didUpdateWidget(_ActionsAnimated oldWidget)`

### `dispose()`

### `build(BuildContext context)`

## class `_CategoryData`

## class `_PieChartPainter extends CustomPainter`

### `paint(Canvas canvas, Size size)`

### `shouldRepaint(_PieChartPainter oldDelegate)`

## class `_MemorableDayData`

### `_parseMonth(String dateStr)`

### `_parseDay(String dateStr)`

## class `_MemorableDaysAnimated extends StatefulWidget`

## class `_MemorableDaysAnimatedState extends State<_MemorableDaysAnimated> with TickerProviderStateMixin`

### `initState()`

### `_startAnimation()`

### `_startCalendarSequence()`

### `_scrollToMonth(int targetMonth)`

### `setState(()`

### `_circleDate()`

### `_showDetails()`

### `_hideDetails()`

### `didUpdateWidget(_MemorableDaysAnimated oldWidget)`

### `dispose()`

### `build(BuildContext context)`

### `_buildSummaryView()`

### `_buildSummaryDayItem(_MemorableDayData day, double progress)`

### `_buildCalendar(_MemorableDayData? currentDay)`

### `_buildMonthGrid(int month, int daysInMonth, int firstDayOfWeek, _MemorableDayData? currentDay)`

### `_buildDayDetails(_MemorableDayData day)`

### `_buildDayIndicators()`

### `_getDaysInMonth(int month, int year)`

### `_getFirstDayOfWeek(int month, int year)`

## class `_TypewriterItem`

## class `_TypewriterEndPageAnimated extends StatefulWidget`

## class `_TypewriterEndPageAnimatedState extends State<_TypewriterEndPageAnimated> with TickerProviderStateMixin`

### `initState()`

### `_startAnimation()`

### `didUpdateWidget(_TypewriterEndPageAnimated oldWidget)`

### `dispose()`

### `build(BuildContext context)`

## class `_TopPhrasesAnimated extends StatefulWidget`

## class `_TopPhrasesAnimatedState extends State<_TopPhrasesAnimated> with TickerProviderStateMixin`

### `initState()`

### `_startAnimation()`

### `didUpdateWidget(_TopPhrasesAnimated oldWidget)`

### `dispose()`

### `build(BuildContext context)`

## class `_BuddyData`

## class `_MyBuddiesAnimated extends StatefulWidget`

## class `_MyBuddiesAnimatedState extends State<_MyBuddiesAnimated> with TickerProviderStateMixin`

### `initState()`

### `_startAnimation()`

### `didUpdateWidget(_MyBuddiesAnimated oldWidget)`

### `dispose()`

### `build(BuildContext context)`

## class `_BigMomentAnimated extends StatefulWidget`

## class `_BigMomentAnimatedState extends State<_BigMomentAnimated> with TickerProviderStateMixin`

### `initState()`

### `_startAnimation()`

### `didUpdateWidget(_BigMomentAnimated oldWidget)`

### `dispose()`

### `build(BuildContext context)`

## class `_SummaryCollageAnimated extends StatefulWidget`

## class `_SummaryCollageAnimatedState extends State<_SummaryCollageAnimated> with TickerProviderStateMixin`

### `initState()`

### `_startAnimation()`

### `didUpdateWidget(_SummaryCollageAnimated oldWidget)`

### `dispose()`

### `_formatNumber(int num)`

### `build(BuildContext context)`

### `_buildStatItem(String value, String label, Color color)`

### `_buildMiniTile(String title, Color color, Widget content)`

### `_buildObsessionRow(String emoji, String value)`
