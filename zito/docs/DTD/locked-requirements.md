# Locked user requirements

**Date:** 2026-12-10  
**Status:** Locked

Three areas: user provisioning, sales rep use cases, and manager use cases. The manager assignment rules are locked. The in app stats dashboard under manager use cases is proposed and not locked.

## User provisioning

Managers and reps sign in through the same process.

Jim (james.rigas), 9 Dec 2026, 11:41 PM (Asia/Karachi), to Faisal, Fahad, and Leeanne. [Mattermost](https://chat.zitomedia.net/residential-customer-app-review/pl/8fbdjmh8n3fzfe8bx36bmhdxir). The log is [Client decisions](chats/client-decisions.md#2026-12-09-jim-keycloak-for-manager-and-rep-sign-in). The outline and the working sign-in steps are [Authentication flow using SSO](sso-authentication.md). Docs is the first tab. Flow is the second tab.

- Keycloak provides SSO and MFA. The DTD app uses OIDC.
- The role, the contractor, and the application permissions are managed in the DTD app.
- A ZiP account is not required for this sign-in.
- A contractor does not use a VPN, and does not need the internal network.
- The app talks to the server over HTTPS. The backend and ZiP stay private.
- The test environment and any interim arrangement are coordinated with Chad. Do not build a sign-in that would be replaced.

| Who | Signs in? | What they do |
|---|---|---|
| Rep | Yes, Keycloak | Works the homes on the territories they hold |
| Contractor manager | Yes, Keycloak | Connects that contractor's reps to territories and homes |
| Contractor | No | The company boundary. Admin keeps the record. |
| Admin | Admin panel | Creates the contractor, the people, the territories, and the homes |

### Flow

1. Admin creates the contractor. The contractor is the company record, not a login.
2. Admin adds the managers and the reps under that contractor, with the role, the contractor, and the permissions. A sales rep is added the same way as a manager. Admin searches iDempiere for that person, selects them, and enrolls them under the contractor. The working steps are on the Flow tab of [Authentication flow using SSO](sso-authentication.md).
3. Those people sign in with Keycloak. The app uses the Keycloak token. DTD reads the role, the contractor, and the permissions from the enrolled record. The login steps are on the Flow tab of [Authentication flow using SSO](sso-authentication.md).
4. Admin creates the territories and the homes on the admin panel. Chris and Nick do that work.
5. The manager connects reps to territories and homes that already exist.

```mermaid
flowchart TD
  admin["Admin panel"] --> people["Add the contractor, the managers, and the reps"]
  admin --> places["Create the territories and the homes"]
  people --> auth["Managers and reps sign in with Keycloak"]
  auth --> held["The DTD app holds the role, the contractor, and the permissions"]
  places --> connect["The manager connects reps to those territories and homes"]
```

## Sales rep use cases

The rep sees the home list and the map for every territory they hold. Every assigned rep sees every home in that territory, including homes another rep has already dispositioned. One downloaded snapshot covers those territories: the polygon and the home pins.

[Disposition list](dispositions-client.md) · [Sale flow](../../../web-docs/prototype-sale-flow.html)

At a home the rep records one of the [15 dispositions](dispositions-client.md), or [starts a sale, or resumes a sale](../../../web-docs/prototype-sale-flow.html#start-sale). Gig Sale shows Gig Speed promos and prices. Mega Sale shows Mega promos and prices. The quoted price matches the screen. The rep selects that plan, then adds the required quantities of modem/ONU and/or eero. Leeanne confirmed this the night of 14 Dec 2026. A process to flag an offer when the quoted price does not match the screen is not locked.

With no signal, the visit or the sale draft stays on the phone. Booking the installation waits until sync. The server then accepts the visit and the sale under that rep.

```mermaid
flowchart TD
  open["Open the home list and the map"] --> pick["Pick one of the 15 names"]
  pick --> visit["Visit disposition: save the name as the visit outcome"]
  pick --> follow["Follow Up / Go Back: save the name, then a date and time"]
  pick --> sale["Gig Sale or Mega Sale: start the sale and save the label"]
  click pick "index.html#/dispositions" "Disposition list"
  click visit "index.html#/dispositions" "Disposition list"
  click follow "index.html#/dispositions" "Disposition list"
  click sale "prototype-sale-flow.html#start-sale" "Sale flow"
```

## Manager use cases

The manager signs in with Keycloak and sees the reps of their contractor. The app uses the Keycloak token. DTD reads the manager role from the enrolled record. The login steps are on the Flow tab of [Authentication flow using SSO](sso-authentication.md). Reps are split into unassigned and assigned. An assigned rep shows each territory, who assigned it, and since when.

The manager connects reps to territories and homes. Creating and editing a territory, including adding or removing homes, is on the admin panel. A manager does not change the territory or the homes.

A rep can hold several territories. A territory can have several active reps. The manager selects and unselects reps, then saves. History records who, when, and a short reason. Every assigned rep sees every home in that territory. Managers direct door splitting outside the app.

ZiP is the source for offers and prices. The app stores the Zito_Franch_Pkg_Rate id. That id translates to M_Product and maps to the ZiP record. The same holds for Eero and equipment. The admin updates these records in the app as they change. The app does not create the price. The admin panel selects which ZiP-approved offers a campaign can use. Prices are not created or maintained in the DTD app. A manager does not create them. Reps sell the offers selected for the campaign. Jim asked on 15 Dec 2026 whether everyone agrees, and that agreement is not recorded. Leeanne's note on the id does not answer that question. On 23 Dec 2026 Faisal described the setup: the admin looks up a ZiP package, sees its details, and associates it with Gig Sale or Mega Sale, and that package is then listed in that section. Add-ons are associated with Gig or Mega, apply to every package of that sale, and are calculated into the total. Leeanne confirmed that package association works for Lookup, Activate, and Inactivate. She asked whether lookup can use the Search Key instead of the record id. That question is open. Whether a 1st Month Free discount is a one-time credit that does not reduce the monthly total is also open: she asked Chris, and his answer is not in the log. See [Client decisions](chats/client-decisions.md#2026-12-23-package-association-add-ons-and-the-1st-month-credit). In a later milestone, an admin can add or retire disposition names. Until then, the app uses the 15 names already composed.

```mermaid
flowchart TD
  login["Sign in with Keycloak"] --> reps["See this contractor's reps"]
  reps --> connect["Connect reps to territories and homes that already exist"]
  connect --> hist["History records who, when, and a short reason"]
  hist --> see["Every assigned rep sees every home"]
```

### In app stats dashboard

**Date:** 2026-12-23  
**Status:** Proposed. Not locked. Waiting for client confirmation.

The assignment rules above stay locked. This flow is the manager view of homes, visits, sales, and exceptions. It locks only after the client confirms it. The confirm note is [Client decisions](chats/client-decisions.md#2026-12-23-draft-ask-in-app-stats-dashboard).

The contractor manager sees that contractor’s reps, assignments, outcomes, and orders. A manager cannot open another contractor’s dashboard. Cross-contractor exceptions sit with Zito sales management. On this dashboard, Exceptions are that contractor’s Not Interested homes, opened from the Exceptions card and narrowed with the filter.

The dashboard shows four cards for the selected period. The default period is this week. This week is Monday through today, in the manager's local time. Today and yesterday are single local days. This year is 1 January through today.

- **Assigned addresses** counts homes assigned to reps. The date is the assignment date.
- **Visits completed** counts homes where a rep recorded a visit, a follow-up, a sale, or Not Interested. The date is the action date.
- **Sales submitted** counts homes with a submitted Gig Sale or Mega Sale. The date is the action date.
- **Exceptions** counts homes whose current status is Not Interested. The date is the action date.

A home is counted once on each card it belongs to. A submitted sale is in Visits completed and in Sales submitted. A Not Interested home is in Visits completed and in Exceptions.

Clicking a card opens the home listing for that card. The listing uses the dashboard period. Each row is a home. The row shows the address, the territory, the assigned rep names, the current status, and the date. The current status is No action, the visit name, Sale submitted, or Not Interested. A submitted sale shows Sale submitted.

The listing has a search bar and a filter icon. Search matches the street address. An empty search shows the filtered list. The filter icon opens a filter screen. Vertical tabs sit on the left. The selected tab shows its options on the right.

- **Reps** is a dropdown multi-select. No reps selected means all reps. When reps are selected, homes for those reps come first.
- **Territories** is a dropdown multi-select. The default is all territories. No territories selected means all territories.
- **Dates** is a single choice: today, yesterday, this week, this year, or custom. Custom needs a start date and an end date. Both are included. The end cannot be before the start. Tapping a date field opens the calendar.
- **Actioned** is a multi-select of the real actions: No action, each visit name, Follow Up / Go Back, and Sales. There is no separate Visited choice, and there is no separate Sales tab. Selecting every visit action means the homes that count as visits. No Actioned choice means all homes.
- **Sales** sits on the Actioned tab as one parent check. Under it are two child checks: Gig Sale and Mega Sale. Checking Sales checks both children. The manager can then uncheck one child and keep the other. If both children are unchecked, Sales unchecks itself. If either child is checked, Sales stays checked. Gig Sale and Mega Sale appear only as those two children.

Opening Assigned addresses leaves Actioned empty, and Sales stays unchecked. Opening Visits completed selects every visit name, Follow Up / Go Back, and Sales with both children. Opening Sales submitted selects Sales, Gig Sale, and Mega Sale. Opening Exceptions selects Not Interested and leaves Sales unchecked.

The filter screen has Apply and Reset. Changes take effect on Apply. Reset returns Dates to this week and clears Reps, Territories, and Actioned back to all, including Sales and both children. The filter icon shows how many of those four groups are narrowed. A date other than this week counts as one. Actioned counts as narrowed when Sales is checked with only one child, or when any other Actioned choice is set.

A home stays in the list when its assignment date or action date falls in the selected dates, and its current status is one of the selected actions.

On an Exceptions row, the manager can set that Not Interested home back to available. The old outcome stays in history, and the home leaves Exceptions.

```mermaid
flowchart TD
  open["Open the in app stats dashboard"] --> cards["See the four cards for this week"]
  cards --> period["Change the period"]
  period --> cards
  cards --> list["Open a card and see the homes"]
  list --> search["Search by street address"]
  list --> filters["Open filters: Reps, Territories, Dates, Actioned"]
  filters --> apply["Apply or Reset"]
  apply --> list
  list --> reopen["On Exceptions, set Not Interested back to available"]
```
