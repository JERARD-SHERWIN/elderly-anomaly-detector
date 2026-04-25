# Power BI Dashboard Design Guide

A complete visual guide for creating an elderly routine monitoring dashboard in Power BI.

## Dashboard Overview

Your Power BI dashboard should provide at-a-glance insights into daily routine patterns and anomalies.

```
┌─────────────────────────────────────────────────────────────────────────┐
│  ELDERLY ROUTINE MONITORING DASHBOARD                                   │
├─────────────────────┬───────────────────────────────────────────────────┤
│                     │                                                   │
│   KPI CARDS (Top)   │           LINE CHART: WAKE TIME TREND             │
│   - Days Monitored  │   Hours  ───────────────────────────────────     │
│   - Anomalies Detected                                                  │
│   - Normal Days     │           Date Filter: [Jan 1] - [Jan 31]       │
│   - Avg Sleep Hours │                                                   │
│                     │                                                   │
├─────────────────────┼───────────────────────────────────────────────────┤
│                     │                                                   │
│   STATUS GAUGE      │      COLUMN CHART: DAILY ACTIVITY LEVEL           │
│   ┌─────────────┐   │   Steps  ───────────────────────────────────     │
│   │ 95% NORMAL  │   │   2000 ┤                                          │
│   └─────────────┘   │        │     ┌─┐     ┌─┐                          │
│                     │   1000 ├─────┤ ├─────┤ ├─────                   │
│                     │        │  ┌─┐│ │ ┌─┐│ │                          │
│                     │        └──┤ ├┘ └─┤ ├┘                            │
│                     │           Date Filter: [Show by date]             │
│                     │                                                   │
├─────────────────────┼───────────────────────────────────────────────────┤
│                     │                                                   │
│   PIE CHART:        │      TABLE: DETAILED HISTORY                      │
│   Status Summary    │      Date │ Wake │ Steps │ Meals │ Sleep │Status│
│                     │      ────┼──────┼───────┼───────┼───────┼───────│
│   █ Normal: 28      │      1/15 │ 7:00 │ 1200  │   3   │  9:30 │ ✓    │
│   █ Anomaly: 2      │      1/14 │ 7:30 │ 1500  │   3   │  10:00│ ✓    │
│   █ Unclear: 1      │      1/13 │ 6:30 │  800  │   2   │  8:00 │ ⚠    │
│                     │      1/12 │ 7:00 │ 1300  │   3   │  9:00 │ ✓    │
│                     │      1/11 │ 8:00 │ 2000  │   4   │ 11:30 │ ✓    │
│                     │                                                   │
└─────────────────────┴───────────────────────────────────────────────────┘
```

---

## Step-by-Step Dashboard Creation

### Section 1: Key Performance Indicators (Top)

Create 4 card visualizations showing overall health metrics:

#### Card 1: Days Monitored
```
Type: Card
Field: COUNT(Date)
Format: General
Title: "Days Monitored"
Subtitle: None
Label: None
```
Expected value: 31 (or your data range)

#### Card 2: Anomalies Detected
```
Type: Card
Field: COUNTIF([AnomalyDetected] = "Yes")
Format: General
Color: Red if > 2, Yellow if 1-2, Green if 0
Title: "Anomalies Detected"
```
Expected value: 2-3 out of 31 days

#### Card 3: Routine Consistency %
```
Type: Card
Field: (Days Without Anomaly / Total Days) * 100
Format: Percentage (0 decimals)
Title: "Routine Consistency"
Subtitle: "% Normal Days"
Color: Green
```
Expected value: 90-95%

#### Card 4: Average Sleep Hours
```
Type: Card
Field: AVG([SleepTime])
Format: Number (1 decimal)
Title: "Average Sleep"
Subtitle: "Hours per night"
Target: 8 hours (for reference)
```
Expected value: 8.5 hours

---

### Section 2: Trend Analysis Charts

#### Chart 1: Wake-Up Time Consistency (Line Chart)
```
Type: Line Chart with Markers
X-axis: Date (ordered by date ascending)
Y-axis: WakeupTime (continuous)
Legend: None
Title: "Morning Wake-Up Time Consistency"
Subtitle: "Track wake times across days"

Configuration:
- Add trend line (optional): Average wake time
- Show data labels: Yes
- Point size: Medium
- Color: Blue for normal, Red for anomalies

Expected Pattern:
- Normal: Cluster around 7:00 AM
- Anomalies: Deviation > 1.5 hours from average
```

Example visual:
```
Time  9:00 ├─────────────────────────────────
      8:30 ├─────●─────────────────●──────────
      8:00 ├─────┼──────●─────────┼──────────
      7:30 ├──●──┼──────┼────●────┼──────────
      7:00 ├──┼──┼──●────┼────┼────┼──●───●──
      6:30 ├──┼──┼──┼────●────┼────┼────────
      6:00 ├──────────────────────────────────
           1  5  10  15  20  25   30
                    Date
```

#### Chart 2: Daily Activity Level (Column Chart)
```
Type: Clustered Column Chart
X-axis: Date (ordered ascending)
Y-axis: Steps (continuous)
Legend: AnomalyDetected (Yes/No)
Title: "Daily Activity Levels"
Subtitle: "Red = Unusual, Blue = Normal"

Configuration:
- Color: Blue for normal, Red for anomalies
- Data labels: Top of bars
- Target line: 1200 steps (typical daily average)
- Y-axis max: 3000 steps

Expected Pattern:
- Normal days: 1000-1800 steps
- Low activity anomalies: < 600 steps
- High activity: > 2500 steps
```

#### Chart 3: Meals Per Day (Line Chart)
```
Type: Line Chart
X-axis: Date
Y-axis: Meals (0-5 range)
Title: "Daily Meal Frequency"
Subtitle: "Nutritional consistency"

Configuration:
- Expected: 3 meals per day
- Anomaly trigger: < 2 or > 5 meals
- Show target line: 3 meals
```

#### Chart 4: Sleep Hours Pattern (Area Chart)
```
Type: Area Chart
X-axis: Date
Y-axis: SleepTime (continuous)
Title: "Sleep Patterns"
Subtitle: "Hours of sleep per night"

Configuration:
- Healthy range: 7.5-9 hours (shaded area)
- Color: Green if in range, Red if outside
- Target line: 8 hours (recommended)
```

---

### Section 3: Summary Visualizations

#### Pie Chart: Anomaly Status Breakdown
```
Type: Pie Chart
Values: COUNT(Date)
Legend: AnomalyDetected
Title: "Routine Status Overview"

Expected Breakdown:
- Normal: 90% (blue segment)
- Anomaly: 8% (red segment)
- Unclear: 2% (yellow segment)

Labels: Show percentage and count
```

#### 100% Stacked Bar Chart: Monthly Consistency
```
Type: Stacked Bar Chart (100%)
X-axis: Month
Y-axis: Percentage
Legend: Status (Normal/Anomaly)
Title: "Monthly Consistency Trend"

Shows: Improvement or degradation over time
```

---

### Section 4: Detailed Data Table

#### Main Data Table
```
Type: Table
Columns (in order):
1. Date (formatted as MM/DD/YYYY)
2. WakeupTime (formatted as H:MM AM/PM)
3. Steps (formatted as number, no decimals)
4. Meals (formatted as number, no decimals)
5. SleepTime (formatted as 0.0 hours)
6. AnomalyDetected (Text: Yes/No)
7. Reasons (Text: comma-separated list)

Sorting: Date (newest first)
Filters: Available for Date, AnomalyDetected
Pagination: 10 rows per page
Row highlighting: Red background if Anomaly = Yes
Conditional formatting: 
  - AnomalyDetected = "Yes" → Red text
  - Steps < 500 → Orange highlight
  - Sleep < 6 hours → Orange highlight
```

---

### Section 5: Filters & Slicers

Add interactive filters accessible from dashboard:

```
┌─ Date Range Slicer ────────────────┐
│ From: [01/01/2024] To: [01/31/2024] │
└────────────────────────────────────┘

┌─ Status Filter ──────────────┐
│ ☑ Normal Days               │
│ ☑ Anomalies                 │
│ ☑ Unclear                   │
│ ⊗ (Select All / Clear All)  │
└──────────────────────────────┘

┌─ Anomaly Type Filter ────────┐
│ ☑ Sleep Disruption          │
│ ☑ Low Activity              │
│ ☑ Meal Irregularity         │
│ ☑ Wake Time Deviation       │
└──────────────────────────────┘
```

---

## Design Best Practices

### Color Scheme
```
Status Indicators:
  ✓ Normal Day:     Green  (#10B981)
  ⚠ Anomaly:        Red    (#EF4444)
  ❓ Unclear:        Yellow (#F59E0B)

Trend Up:           Green  (#22C55E)
Trend Down:         Red    (#EF4444)
Neutral/Baseline:   Blue   (#3B82F6)
```

### Layout Guidelines
1. **Top Section**: KPI cards (high-level overview)
2. **Middle Section**: Trend charts (historical patterns)
3. **Bottom Section**: Details (data table for deep-dive)
4. **Right Side**: Filters and controls

### Interactivity
- Enable cross-filtering between visualizations
- Clicking date in chart filters table
- Clicking status in pie chart shows only those days
- Date range filter affects all visualizations

### Mobile Responsive
- Stack visualizations vertically on mobile
- Increase font sizes for readability
- Simplify table to 3-4 key columns

---

## Loading Sample Data

Before creating visualizations, load the sample data:

```bash
# In your Django project terminal:
python powerbi_manage.py export-csv
```

This creates `powerbi_export.csv` with sample routine data including:
- 7 days of data (Jan 9-15, 2024)
- 1 clear anomaly: Jan 9 (3 AM wake time, 200 steps, 1 meal)
- Realistic patterns for other days

Then in Power BI:
1. **Get Data** → **Upload CSV**
2. Select `powerbi_export.csv`
3. Power BI auto-creates a dataset
4. Create report from dataset

---

## Expected Outcomes

After proper setup, your dashboard will:

✓ Show anomalies within 24 hours of detection
✓ Display trends over weeks/months
✓ Alert caregivers to unusual patterns
✓ Track improvement over time
✓ Provide historical context for each day
✓ Enable early intervention planning

---

## Advanced Features (Optional)

### Anomaly Explanations
Add a tooltip field showing why anomaly was detected:
```
Field: Reasons
Header: "Why This was Flagged"
Shows: "Low activity (325 vs 1200 avg), 
        Early wake time (3am vs 7am typical)"
```

### Trend Comparison
Show selected day vs. monthly average:
```
Selected Day Stats vs Monthly Average
- Wake Time: 6:45 AM vs 7:10 AM (-25 min)
- Steps: 450 vs 1,195 (-745)
- Sleep: 7.5 hrs vs 8.3 hrs (-48 min)
```

### Predictive Indicator
Add risk score (0-100) for next anomaly:
```
Risk Score: 35/100
Based on: Increasing late nights,
          Declining activity trends
```

---

## Dashboard Refresh Schedule

Recommended refresh schedule:
- **Automatic**: Every 2 hours (if using Direct Query)
- **Manual**: Daily evening update (if using imported data)
- **Real-time**: Every 15 minutes if monitoring live data

---

## Sharing the Dashboard

Once complete, share with:
1. **Patient/User**: Full view to self-monitor
2. **Family/Caregivers**: Alert-focused view (filter to anomalies only)
3. **Healthcare Provider**: Comprehensive view with all details

Different users can see different perspectives of the same dashboard.

---

## Troubleshooting Dashboard

| Issue | Solution |
|-------|----------|
| Blank visualizations | Check if data loaded correctly in dataset |
| Wrong date format | Click field settings → adjust date format |
| Missing values | Ensure column names match exactly |
| Slow to load | Reduce date range or add filter defaults |
| Filters not working | Check cross-filter direction is enabled |

---

**Next Steps**: Create your Power BI dashboard using this guide, then test with real routine data from the web form!
