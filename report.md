# Campus Help Desk: Lab Report

**Name:** Misbah Noureen  
**Registration:** 587450  
**Course:** Introduction to ICT

## 1. Design and why I chose it:

I created a single HTML page for the Campus Computer Lab Help Desk. It contains a title, a short description and three numbered instructions explaining how students 
can report a computer problem. I used a separate CSS file (style.css) to keep the design separate from the HTML content. I chose a simple layout because it is easy 
to read and understand.


## 2. The 200 and 404 requests

**200 Request:** The style.css file was found and successfully loaded by the browser.

**404 Request:** I intentionally requested abc.png, which does not exist on the server.

A 404 error does not mean that the server is down. It means the server received the request but could not find the requested file. If the server were down, 
it would not be able to send this response.


## 3. Data cleaning and query results

I cleaned the device records by making the following changes:

- Removed extra spaces around "desktop".
- Standardized capital letters in device types and statuses.
- Removed the duplicate D203 record because both records had the same printer and owner.
- Filled the missing D203 status with "Repair" using the other D203 record. This assumption should be confirmed by the lab staff.

**SQL Queries and Results**

**Query 1: Which devices need repair?**

```sql
SELECT device_id, device_type
FROM devices
WHERE status = 'Repair';
```

Result: D203 (Printer), D206 (Desktop).

**Query 2: Which devices are spare?**

```sql
SELECT device_id, device_type
FROM devices
WHERE status = 'Spare';
```

Result: D205 (Router).

**Query 3: How many devices are there of each type?**

```sql
SELECT device_type, COUNT(*)
FROM devices
GROUP BY device_type;
```

Result:
- Desktop: 2
- Laptop: 2
- Printer: 1
- Router: 1


## 4. Program test cases

I developed a multiple backup copies feature in my Python backup estimator. The program takes file sizes, adds them using a loop, checks available storage and calculates the 
estimated backup time.

| Input | Predicted Result | Actual Result |
|---|---|---|
| Files: 100, 200, 300 MB; Storage: 1 GB; Speed: 10 Mbps | 600 MB, fits, 480 seconds | 600 MB, fits, 480 seconds |
| 2 files, first file size: -5 MB | Rejects invalid input and asks again | Rejected and asked again |
| Files: 100, 200, 300 MB; 2 copies; Storage: 2 GB; Speed: 10 Mbps | 1200 MB, fits, 960 seconds | 1200 MB, fits, 960 seconds |

The program rejects invalid file sizes and uses the formula:

Time in seconds = (Total MB × 8) ÷ Speed in Mbps.


## 5. Cloud and virtual machine plan

| Item | Where | Service Model | Reason |
|---|---|---|---|
| Working files and database | Local PC | Not hosted | Quick access and offline use |
| Backup copy of records | Google Drive | SaaS | Keeps a backup if the PC fails |
| Source code | GitHub | SaaS | Tracks changes and allows collaboration |
| Linux practice | VirtualBox VM on lab PC | Not hosted | Provides a safe environment for practice |

I shared a fictional file with Viewer access and then removed the access.

**Risks and Solutions**

| Risk | How to Reduce It |
|---|---|
| Wrong person sees a file | Use restricted, view-only sharing and remove access afterwards. |
| Account is stolen | Use a strong password and two-step verification. |
| Backup is missing or outdated | Back up regularly and test that the backup opens correctly. |



## 6. Problem, solution and improvement

**Problem:** Git displayed "nothing to commit" after I added the multiple backup copies feature because the new code had not been saved in the file inside the helpdesk folder.

**Solution:** I opened the correct file from the command window, saved the updated code and committed the changes again.

**Improvement:** In the future, I would add a reporting form to the web page so students can submit their problems directly. I would also add a low-storage warning to the backup estimator.