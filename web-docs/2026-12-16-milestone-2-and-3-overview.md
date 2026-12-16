# ZITO Door-to-Door: Admin Panel and Mobile App Overview

Prepared on 16 December 2026.

Milestone 2 & 3.

**Admin URL:** http://zipsand-csr-staging-base.zito.media/dtd-admin/login

This file is the overview Faisal will share with the client. It records what the PDF states. It is not a new client decision.

## Demo login credentials

Use these accounts to try the admin panel and the mobile app.

| Role | Sign in to | Email / username | Password |
|---|---|---|---|
| Admin | Admin panel | chris@zito.local | Password123! |
| Manager | Mobile app | manager.demo@example.com | Password123! |
| Sales Rep | Mobile app | dtd.user | WohTwPQ1bg |

## User roles

| Role | Where they work | Main responsibilities |
|---|---|---|
| Admin | Admin panel | Manage contractors, managers, sales reps and territories, and view overall statistics |
| Manager | Mobile app | Add territories and assign them to sales reps |
| Sales Rep | Mobile app | Work assigned territories and update sale statuses |

## Admin panel

### Login

The admin signs in to access the panel.

### Dashboard

The dashboard gives the admin a summary of the following totals:

- Contractors
- Territories
- Sales reps
- Managers

### Contractors

The admin can add new contractors and edit existing ones. When editing a contractor, only the name can be changed.

Opening a contractor allows the admin to:

- Add managers to the contractor
- Add sales reps to the contractor
- Add territories

**Assignment rule:** each manager and each sales rep can belong to only one contractor. Once added to a contractor, that person is no longer shown as available to any other contractor.

### Territories and addresses

The admin can add addresses within a territory and delete them when they are no longer needed.

### Managers

The admin can add a new manager by providing:

- Name
- Email
- Password

### Dispositions

The Dispositions section shows the list of dispositions that have been added to the system.

### Account

The admin can update the email address and password for their account.

## Mobile app

The mobile app supports two roles: Manager and Sales Rep.

### Manager

After logging in, a manager can:

- Add a territory
- Assign that territory to a sales rep

### Sales Rep

After logging in, a sales rep can:

- View their assigned territories
- Filter between territories when more than one is assigned
- Download maps for offline use
- Update the sale status

## How it works together

1. The admin adds a contractor.
2. The admin adds managers and sales reps to that contractor.
3. Territories are added by the admin in the panel or by a manager in the app.
4. The manager assigns a territory to a sales rep.
5. The sales rep opens the assigned territory, downloads the offline map if needed, and updates sale statuses in the field.

## Note

**Editing:** at present, only the contractor name can be edited. Editing of other details is not yet enabled. Once you confirm the fields required in the process, we will enable editing for them in the next milestone.

**User accounts:** sales reps are currently imported from Zito, while managers are created directly within DTD. A future SSO integration will handle provisioning for all users.

**Offline data:** saving data locally while offline is not yet fully working. We are holding off on completing it until the data schema is stable.

**Network access restriction:** The DTD APIs and admin panel are currently restricted to the internal DTD network. Testers outside this network, or those without explicit network access, cannot use the app. This limitation will be resolved once public network configurations are finalized.
