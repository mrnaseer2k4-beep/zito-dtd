# Draft — Client ask: in app stats dashboard (not sent)

**To:** Leeanne  
**From:** Faisal  
**Status:** Composed 2026-12-23. Not sent. Not locked.  
**Requirement:** [Locked user requirements](../locked-requirements.md), Manager use cases, In app stats dashboard.

---

## Message (paste)

Hi Leeanne,

We want to lock the contractor manager stats screen in the app. Please confirm the flow below, or tell us what to change.

The contractor manager sees that contractor’s reps, assignments, outcomes, and orders. A manager cannot open another contractor’s dashboard. Cross-contractor exceptions sit with Zito sales management. On this dashboard, Exceptions are that contractor’s Not Interested homes, opened from the Exceptions card and narrowed with the filter.

The dashboard has four cards. The default period is this week, meaning Monday through today in the manager’s local time. The manager can also choose today, yesterday, this year, or a custom start and end date. This year is 1 January through today. On a custom range, both dates are required, the end cannot be before the start, and both dates are included.

- Assigned addresses counts homes assigned to reps. It uses the assignment date.
- Visits completed counts homes where a rep recorded a visit, a follow-up, a sale, or Not Interested. It uses the date of that action.
- Sales submitted counts homes with a submitted Gig Sale or Mega Sale. It uses the date of that action.
- Exceptions counts homes whose current status is Not Interested. It uses the date of that action.

A home is counted once on each card it belongs to. A submitted sale appears in Visits completed and in Sales submitted. A Not Interested home appears in Visits completed and in Exceptions.

Tapping a card opens the home list for that card, with the same period. Each row is a home. The row shows the address, the territory, the assigned rep names, the current status, and the date. The status is No action, the visit name, Sale submitted, or Not Interested.

The list has a search bar and a filter icon. Search matches the street address. The filter icon opens a filter screen. The left side has Reps, Territories, Dates, and Actioned. The right side shows the options for the selected tab.

- Reps is a multi-select. None selected means all reps. When reps are selected, their homes come first.
- Territories is a multi-select. The default is all territories.
- Dates is one choice: today, yesterday, this week, this year, or custom.
- Actioned is a multi-select of the real actions: No action, each visit name, Follow Up / Go Back, and Sales. There is no separate Visited choice, and there is no separate Sales tab. Selecting every visit action shows the homes that count as visits.
- Sales is one parent check on the Actioned tab. Under it are Gig Sale and Mega Sale. Checking Sales checks both. The manager can then keep only Gig Sale or only Mega Sale. If both are unchecked, Sales unchecks itself.

Assigned addresses opens with every home, and Sales stays unchecked. Visits completed opens with every visit action selected, and Sales with both Gig Sale and Mega Sale. Sales submitted opens with Sales, Gig Sale, and Mega Sale selected. Exceptions opens with Not Interested selected, and Sales stays unchecked.

Apply saves the filters. Reset returns the dates to this week and clears the other filters back to all, including Sales.

On an Exceptions row, the manager can set that Not Interested home back to available. The old outcome stays in history, and the home leaves Exceptions.

Please confirm this, or send the change you want. We will lock it after that.

Thanks,  
Faisal
