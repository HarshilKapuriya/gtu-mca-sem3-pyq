"""Curated syllabus enhancements, groupings, and solutions for MAD (MC03094031)."""

SUBJECT_META = {
    "slug": "mad",
    "shortName": "MAD",
    "accentColor": "#059669",
    "unitOverrides": {
        1: {
            "title": "Basics of Android",
            "topics": [
                "Android SDK & Platform Features",
                "AndroidManifest.xml & Components",
                "Application & Activity Lifecycle",
                "Externalizing Resources",
            ],
        },
        2: {
            "title": "User Interface, Layouts & Intents",
            "topics": [
                "Android Layouts (Linear, Relative, Constraint)",
                "Views, Widgets & XML Form Design",
                "Fragments & Adapters",
                "Intents & Broadcast Receivers",
            ],
        },
        3: {
            "title": "Working with Data & Background Services",
            "topics": [
                "SharedPreferences vs. File Storage",
                "SQLite Databases (SQLiteOpenHelper, ContentValues, Cursor)",
                "Content Providers",
                "Services & Service Lifecycle",
            ],
        },
        4: {
            "title": "Enhancing User Experience",
            "topics": [
                "Action Bar & Menus (Options, Context, Popup)",
                "Dialogs (AlertDialog) & Toasts",
                "Notifications (NotificationChannel & Builder)",
                "Screen Sizes, Densities & Drawables",
                "Frame-by-Frame & Tween Animations",
            ],
        },
        5: {
            "title": "Advanced Android: Media, Camera & Telephony",
            "topics": [
                "Audio & Video Playback (MediaPlayer / VideoView)",
                "Camera API & Image Capture",
                "TelephonyManager & SmsManager",
            ],
        },
        6: {
            "title": "Publishing & Monetizing Your App",
            "topics": [
                "App Signing, Publishing & Distribution",
                "Monetization Strategies",
            ],
        },
        7: {
            "title": "Web Services (Lab Implementation Only)",
            "topics": [
                "REST/JSON & XML Web Services",
                "Authentication via Web Services",
            ],
        },
    },
}

QUESTIONS = [
    {
        "id": "mad-01",
        "unitNumber": 3,
        "topics": ["SQLite Databases (SQLiteOpenHelper, ContentValues, Cursor)"],
        "coreRelevance": 13,
        "primaryQuestion": "What is SQLite in Android? Explain SQLiteOpenHelper, ContentValues, and Cursor with sequential steps and code for database creation, insertion, updating, querying, and deletion (e.g., tblemployee).",
        "sources": [
            ("Winter 2025", "Q.3 OR (a)"),
            ("Summer 2026", "Q.3 (b)"),
            ("Summer 2026", "Q.3 OR (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**SQLite** is a small, fast, built-in relational database included directly inside every Android phone (`android.database.sqlite`). Unlike big databases like MySQL that need a separate server running on the internet, SQLite saves your app's tables right inside one private `.db` file on the phone (`/data/data/<package>/databases/`) and supports standard SQL commands (`CREATE`, `INSERT`, `SELECT`, `UPDATE`, `DELETE`) offline.

---

### 2. Detailed Explanation

#### 4 Main Classes Used in Android SQLite
1. **`SQLiteOpenHelper` (`android.database.sqlite.SQLiteOpenHelper`):**
   - A helper class you extend to **create** the database the first time the app runs and **upgrade** tables when your app version increases.
   - `onCreate(SQLiteDatabase db)`: Runs once automatically when the `.db` file does not exist yet—used to run `CREATE TABLE`.
   - `onUpgrade(SQLiteDatabase db, int oldVersion, int newVersion)`: Runs automatically whenever you increase `DATABASE_VERSION`, updating old tables safely.
   - Gives you database access via `getWritableDatabase()` (to add/edit/delete rows) and `getReadableDatabase()` (to read rows).
2. **`SQLiteDatabase`:**
   - The main class that actually runs queries using clean helper methods (`insert()`, `update()`, `delete()`, `query()`) or raw SQL (`execSQL()`, `rawQuery()`).
3. **`ContentValues` (`android.content.ContentValues`):**
   - A simple **key–value box** (like a map) holding `"column_name" -> value` pairs.
   - Passed safely into `insert()` and `update()` instead of gluing raw SQL strings—stopping SQL injection bugs and quote errors!
4. **`Cursor` (`android.database.Cursor`):**
   - A **moving row pointer** returned whenever you read rows with `query()` or `rawQuery()`.
   - Starts right before row 0 (`-1`). Use `moveToFirst()` and `moveToNext()` to step through every matching row, extract column data with `getInt()` / `getString()` / `getColumnIndexOrThrow()`, and always call **`cursor.close()`** when finished!

#### Comparison: SQLite vs. Other Storage Options
| Point | SQLite Database | SharedPreferences | Internal File Storage |
|---|---|---|---|
| **Best Used For** | Structured tables with many rows & columns | Tiny settings (`darkMode = true`) | Full text files, PDFs, or images |
| **Search Power** | Full SQL (`WHERE`, `ORDER BY`, `JOIN`) | Only lookup by exact key | Read file line by line |
| **Phone Folder** | `/data/data/<pkg>/databases/` | `/data/data/<pkg>/shared_prefs/` | `/data/data/<pkg>/files/` |

---

### 3. Visual Data Flow Architecture

```text
+-------------------+     ContentValues      +-------------------------+
| Your Activity UI  | ---------------------> | EmployeeDBHelper        |
| (Java / Kotlin)   |                        | (extends SQLiteOpenHelper)
+-------------------+                        +------------+------------+
         ^                                                |
         | Cursor rows                       getWritableDatabase() /
         | (moveToNext, getString)           getReadableDatabase()
         |                                                v
+--------+----------+    insert / query      +-------------------------+
| Display List/Text | <--------------------- | SQLiteDatabase          |
+-------------------+    update / delete     | (/databases/company.db) |
                                             +-------------------------+
```

---

### 4. Step-by-Step Worked Example (`tblemployee` CRUD)

Below are the exact steps to create table `tblemployee(emp_id, emp_name)` and run **Insert, Query (Retrieve), Update, and Delete**:

#### Step 1: Create `EmployeeDBHelper` extending `SQLiteOpenHelper`
```java
package com.example.employeedb;

import android.content.ContentValues;
import android.content.Context;
import android.database.Cursor;
import android.database.sqlite.SQLiteDatabase;
import android.database.sqlite.SQLiteOpenHelper;
import java.util.ArrayList;
import java.util.List;

public class EmployeeDBHelper extends SQLiteOpenHelper {

    private static final String DATABASE_NAME = "company.db";
    private static final int DATABASE_VERSION = 1;

    public static final String TABLE_EMPLOYEE = "tblemployee";
    public static final String COL_EMP_ID = "emp_id";
    public static final String COL_EMP_NAME = "emp_name";

    public EmployeeDBHelper(Context context) {
        super(context, DATABASE_NAME, null, DATABASE_VERSION);
    }

    // Step 1a: Create tblemployee table on first run
    @Override
    public void onCreate(SQLiteDatabase db) {
        String createTableSQL = "CREATE TABLE " + TABLE_EMPLOYEE + " ("
                + COL_EMP_ID + " INTEGER PRIMARY KEY AUTOINCREMENT, "
                + COL_EMP_NAME + " TEXT NOT NULL)";
        db.execSQL(createTableSQL);
    }

    // Step 1b: Handle version upgrades cleanly
    @Override
    public void onUpgrade(SQLiteDatabase db, int oldVersion, int newVersion) {
        db.execSQL("DROP TABLE IF EXISTS " + TABLE_EMPLOYEE);
        onCreate(db);
    }

    // Step 2: Insert employee using ContentValues
    public long insertEmployee(String empName) {
        SQLiteDatabase db = this.getWritableDatabase();
        ContentValues values = new ContentValues();
        values.put(COL_EMP_NAME, empName);

        long newRowId = db.insert(TABLE_EMPLOYEE, null, values);
        db.close();
        return newRowId; // returns -1 if failed
    }

    // Step 3: Read all employee records using Cursor
    public List<String> getAllEmployees() {
        List<String> employeeList = new ArrayList<>();
        SQLiteDatabase db = this.getReadableDatabase();

        Cursor cursor = db.query(
                TABLE_EMPLOYEE,
                new String[]{COL_EMP_ID, COL_EMP_NAME},
                null, null, null, null,
                COL_EMP_ID + " ASC"
        );

        if (cursor != null && cursor.moveToFirst()) {
            int idIdx = cursor.getColumnIndexOrThrow(COL_EMP_ID);
            int nameIdx = cursor.getColumnIndexOrThrow(COL_EMP_NAME);
            do {
                int id = cursor.getInt(idIdx);
                String name = cursor.getString(nameIdx);
                employeeList.add("ID: " + id + " | Name: " + name);
            } while (cursor.moveToNext());
            cursor.close();
        }
        db.close();
        return employeeList;
    }

    // Step 4: Update employee name by ID
    public int updateEmployee(int empId, String newName) {
        SQLiteDatabase db = this.getWritableDatabase();
        ContentValues values = new ContentValues();
        values.put(COL_EMP_NAME, newName);

        int rowsAffected = db.update(
                TABLE_EMPLOYEE,
                values,
                COL_EMP_ID + " = ?",
                new String[]{String.valueOf(empId)}
        );
        db.close();
        return rowsAffected;
    }

    // Step 5: Delete an employee by ID
    public int deleteEmployee(int empId) {
        SQLiteDatabase db = this.getWritableDatabase();
        int rowsDeleted = db.delete(
                TABLE_EMPLOYEE,
                COL_EMP_ID + " = ?",
                new String[]{String.valueOf(empId)}
        );
        db.close();
        return rowsDeleted;
    }
}
```

#### Step 6: Call These Methods Inside `MainActivity`
```java
EmployeeDBHelper dbHelper = new EmployeeDBHelper(this);
long rowId = dbHelper.insertEmployee("Aarav Patel");     // Insert
List<String> list = dbHelper.getAllEmployees();          // Read via Cursor
dbHelper.updateEmployee((int) rowId, "Aarav K. Patel");  // Update
dbHelper.deleteEmployee((int) rowId);                    // Delete
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Built into Android (zero setup), fast offline SQL queries, safe atomic saves (won't corrupt mid-save), and keeps app data private.
- **Disadvantages:** Running giant queries on the main UI screen thread freezes the app (ANR); writing manual `Cursor` loops takes more code unless using Jetpack **Room**.
- **Applications:** Offline notes, student attendance apps, local expense trackers, WhatsApp local message storage.

---

### 6. Exam Memory Hook
- **4 Core Classes:** `SQLiteOpenHelper` (create/upgrade) -> `SQLiteDatabase` (run queries) -> `ContentValues` (save values safely) -> `Cursor` (read rows back).
- **Cursor Loop Pattern:** `if (cursor.moveToFirst()) { do { ... } while (cursor.moveToNext()); cursor.close(); }`.
- **Safe Condition Rule:** Always pass `COL_EMP_ID + " = ?"` with `new String[]{id}` to prevent SQL errors/injection!""",
        "examTip": "SQLite appeared 3 times across just 2 papers! Memorize `SQLiteOpenHelper` (`onCreate`, `onUpgrade`), `ContentValues.put()`, and the `Cursor` `moveToFirst()` / `moveToNext()` loop.",
    },
    {
        "id": "mad-02",
        "unitNumber": 1,
        "topics": ["Application & Activity Lifecycle"],
        "coreRelevance": 13,
        "primaryQuestion": "What is an Activity in Android? Explain the Android Activity lifecycle with a block diagram, callback methods, and an example.",
        "sources": [
            ("Winter 2025", "Q.1 (a)"),
            ("Summer 2026", "Q.1 (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
An **Activity** (`android.app.Activity`) is **one single visible screen** in an Android app where the user sees buttons, text, and interacts (for example, a Login screen, Home feed, or Payment page). Just like separate rooms in a college building, an app usually has many Activities (`HomeActivity -> ProductActivity -> PaymentActivity`), and Android controls opening, pausing, hiding, and closing them using **7 lifecycle callback methods**.

---

### 2. Detailed Explanation

Whenever a user opens an app, gets a phone call, switches to WhatsApp, or rotates the screen, Android runs specific **lifecycle methods** automatically so your app doesn't lose data or waste battery:

#### The 7 Lifecycle Methods in Order
1. **`onCreate(Bundle savedInstanceState)`:**
   - Runs once when the screen is first created. Used to load the XML design (`setContentView()`), link buttons (`findViewById`), and restore saved form text.
2. **`onStart()`:**
   - Runs right after `onCreate()` (or after `onRestart()`). Makes the screen **visible** on the display, though the user cannot tap buttons just yet.
3. **`onResume()`:**
   - Brings the screen to the **very front** so it is fully active and ready for user taps! Stays here until another popup or app takes focus. Start cameras, sensors, or music here.
4. **`onPause()`:**
   - First warning that the user is leaving (for instance, a small permission popup covers half the screen, leaving your screen **partly visible**).
   - **Must stay super fast:** pause animations/video and release sensors so the new popup opens smoothly.
5. **`onStop()`:**
   - Runs when your screen is **completely hidden** (e.g., user pressed Home or opened another full-screen app).
   - Good place for heavier cleanup: save drafts to the database and release network handles.
6. **`onRestart()`:**
   - Runs **only** when a hidden (`onStop`) screen comes back to the front (`onRestart() -> onStart() -> onResume()`).
7. **`onDestroy()`:**
   - Final cleanup method before Android throws the screen out of RAM (either user pressed **Back**, `finish()` ran, or screen rotated).

#### Quick Lifecycle Table
| Method | Can User See Screen? | Can User Tap It? | What Should Code Do Here? |
|---|---|---|---|
| `onCreate()` | Not yet | No | Load XML layout, find views, restore `Bundle` |
| `onStart()` | Becoming visible | No | Get UI ready before user interacts |
| `onResume()` | **Yes (Full Front)** | **Yes** | Start music, animations, camera preview |
| `onPause()` | Partly visible | No | Pause video/timers quickly |
| `onStop()` | **Hidden (Background)** | No | Save permanent data & close heavy connections |
| `onRestart()` | Hidden -> Coming back | No | Refresh data before returning to `onStart()` |
| `onDestroy()` | Closing / Removed | No | Final cleanup of threads & listeners |

---

### 3. Visual Lifecycle Block Diagram

```text
                        [ Activity Launched ]
                                  |
                                  v
                           +-------------+
                           | onCreate()  |
                           +------+------+
                                  |
                                  v
                           +-------------+
       +-----------------> |  onStart()  | <-------------------+
       |                   +------+------+                     |
       |                          |                            |
       |                          v                            |
       |                   +-------------+             +-------+-------+
       |                   | onResume()  |             |  onRestart()  |
       |                   +------+------+             +---------------+
       |                          |                            ^
       |                          v                            |
       |               [ Activity Running ]                    |
       |              (Visible & User Tapping)                 |
       |                          |                            |
       |         Another popup/screen takes focus              |
       |                          v                            |
       |                   +-------------+                     |
       |   User comes back |  onPause()  |                     |
       +-------------------+------+------+                     |
     (if still partly             |                            |
      visible)       Screen completely hidden                  |
                                  v                            |
                           +-------------+  User returns to    |
                           |  onStop()   |  this screen -------+
                           +------+------+
                                  |
             Back button pressed or OS frees RAM
                                  v
                           +-------------+
                           | onDestroy() |
                           +------+------+
                                  |
                                  v
                       [ Activity Closed ]
```

---

### 4. Step-by-Step Worked Example (`MainActivity.java`)

A note-writing screen logging every step and saving the typed note safely if the phone rotates:

```java
package com.example.lifecycle;

import android.os.Bundle;
import android.util.Log;
import android.widget.EditText;
import androidx.annotation.NonNull;
import androidx.appcompat.app.AppCompatActivity;

public class MainActivity extends AppCompatActivity {

    private static final String TAG = "LifecycleDemo";
    private static final String KEY_DRAFT = "saved_draft_text";
    private EditText etNote;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        etNote = findViewById(R.id.etNote);

        // Bring back typed note if screen rotated
        if (savedInstanceState != null) {
            etNote.setText(savedInstanceState.getString(KEY_DRAFT, ""));
        }
        Log.d(TAG, "onCreate ran");
    }

    @Override
    protected void onStart() {
        super.onStart();
        Log.d(TAG, "onStart ran — Screen visible");
    }

    @Override
    protected void onResume() {
        super.onResume();
        Log.d(TAG, "onResume ran — User can tap now");
    }

    @Override
    protected void onPause() {
        super.onPause();
        Log.d(TAG, "onPause ran — Pause timers/music");
    }

    @Override
    protected void onStop() {
        super.onStop();
        Log.d(TAG, "onStop ran — Screen hidden, save heavy work");
    }

    @Override
    protected void onRestart() {
        super.onRestart();
        Log.d(TAG, "onRestart ran — Coming back from background");
    }

    @Override
    protected void onSaveInstanceState(@NonNull Bundle outState) {
        super.onSaveInstanceState(outState);
        outState.putString(KEY_DRAFT, etNote.getText().toString());
    }

    @Override
    protected void onDestroy() {
        super.onDestroy();
        Log.d(TAG, "onDestroy ran — Screen removed");
    }
}
```

**What Prints in Logcat:**
1. Open App: `onCreate -> onStart -> onResume`
2. Press Home: `onPause -> onStop`
3. Reopen App: `onRestart -> onStart -> onResume`
4. Press Back: `onPause -> onStop -> onDestroy`

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Saves phone battery cleanly when hidden, prevents freezes during phone calls, and remembers your place when switching apps.
- **Disadvantages:** Rotating the phone destroys and rebuilds the screen (`onDestroy -> onCreate`), so developers must save typed input via `onSaveInstanceState` or `ViewModel`.
- **Applications:** Every visible mobile page—Login screen, Chat screen, Checkout screen, Settings screen.

---

### 6. Exam Memory Hook
- **7 Methods in Order:** `onCreate` -> `onStart` -> `onResume` -> (`onPause` -> `onStop` -> [`onRestart` -> `onStart`]) -> `onDestroy`.
- **Easy Pair Trick:** **Start / Stop** (visibility), **Resume / Pause** (user tapping), **Create / Destroy** (full screen life).
- **Mandatory Super Rule:** Always write `super.onXxx()` on the first line of every lifecycle method!""",
        "examTip": "Draw the **7-method flowchart** including the **`onRestart()` loop** from `onStop()` back to `onStart()`, and clearly distinguish `onPause()` vs `onStop()`.",
    },
    {
        "id": "mad-03",
        "unitNumber": 2,
        "topics": ["Android Layouts (Linear, Relative, Constraint)"],
        "coreRelevance": 13,
        "primaryQuestion": "What is a Layout in Android? List the supported layout types and explain LinearLayout and RelativeLayout with key properties and XML examples.",
        "sources": [
            ("Winter 2025", "Q.1 (b)"),
            ("Summer 2026", "Q.2 (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
A **Layout** (`android.view.ViewGroup`) is an invisible box/container that controls **where buttons, text, and images sit on the screen**. Just like a **house floor plan** decides where beds and tables go inside rooms, Android XML layouts inside `res/layout/` arrange visual UI widgets neatly across different phone sizes.

---

### 2. Detailed Explanation

#### Common Layouts Supported by Android
1. **`LinearLayout`:** Lines items up cleanly in **one direction**—either side-by-side in a horizontal row, or stacked top-to-bottom in a vertical column.
2. **`RelativeLayout`:** Places items **relative to other items** (like *"below Title"* or *"to the right of Photo"*) or stuck to parent walls (*"align bottom"*).
3. **`ConstraintLayout`:** Modern default layout connecting every widget with stretchable links/constraints without nesting boxes inside boxes.
4. **`FrameLayout`:** Stacks items right on top of each other (used for Fragment containers or floating badges on photos).
5. **`TableLayout`:** Organizes items neatly in spreadsheet-like rows (`TableRow`) and columns.
6. **`ScrollView` / `HorizontalScrollView`:** Wraps a tall form so users can swipe up/down without cutting off fields.
7. **`GridLayout`:** Arranges widgets cleanly in a multi-row, multi-column grid.

#### Deep Dive: `LinearLayout` (4 Important XML Properties)
- **`android:orientation`:** Decides direction (`"vertical"` = stacked column, `"horizontal"` = side-by-side row).
- **`android:layout_weight`:** Shares leftover width or height by ratio (usually paired with `0dp` width or height so buttons split space 50/50 cleanly).
- **`android:weightSum`:** Sets the maximum weight cap on the parent container (e.g., `weightSum="2"`).
- **`android:gravity` vs. `android:layout_gravity`:** `gravity` centers text **inside** a widget; `layout_gravity` moves the **whole widget itself** inside its parent box!

#### Deep Dive: `RelativeLayout` (4 Important XML Properties)
- **`android:layout_below="@id/tvUsername"` / `layout_above`:** Places a view directly below or above another view.
- **`android:layout_toEndOf="@id/ivProfile"` / `layout_toStartOf`:** Places a view to the right or left of another view.
- **`android:layout_alignParentBottom="true"` / `alignParentTop`:** Pins a widget to the bottom or top edge of the screen.
- **`android:layout_centerInParent="true"` / `centerHorizontal`:** Centers a widget cleanly in the screen middle.

---

### 3. Layout Comparison Table

| Layout Name | How Items Line Up | Best Used For |
|---|---|---|
| **`LinearLayout`** | 1 vertical column OR 1 horizontal row | Simple forms, equal-width button bars |
| **`RelativeLayout`** | Next to sibling IDs or parent screen walls | Profile headers + bottom-pinned buttons |
| **`ConstraintLayout`** | Connected by flexible links (no nesting) | Complex screens staying fast to draw |
| **`FrameLayout`** | Layered on top of each other | Fragments, floating text over images |
| **`TableLayout`** | Neat rows (`TableRow`) and columns | Calculators, summary scoreboards |

---

### 4. Step-by-Step Worked Examples (XML)

#### Example A: `LinearLayout` Login Form + 50/50 Button Bar
```xml
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="16dp">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_gravity="center_horizontal"
        android:text="Student Registration"
        android:textSize="20sp"
        android:textStyle="bold" />

    <EditText
        android:id="@+id/etName"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="12dp"
        android:hint="Enter Full Name"
        android:inputType="textPersonName" />

    <!-- Nested Horizontal row sharing 50/50 space via layout_weight -->
    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="16dp"
        android:orientation="horizontal"
        android:weightSum="2">

        <Button
            android:id="@+id/btnReset"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_weight="1"
            android:text="Reset" />

        <Button
            android:id="@+id/btnSave"
            android:layout_width="0dp"
            android:layout_height="wrap_content"
            android:layout_marginStart="8dp"
            android:layout_weight="1"
            android:text="Save" />
    </LinearLayout>
</LinearLayout>
```

#### Example B: `RelativeLayout` Header Card + Bottom Logout Button
```xml
<RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:padding="16dp">

    <ImageView
        android:id="@+id/ivProfile"
        android:layout_width="64dp"
        android:layout_height="64dp"
        android:layout_alignParentStart="true"
        android:layout_alignParentTop="true"
        android:src="@mipmap/ic_launcher" />

    <TextView
        android:id="@+id/tvUsername"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginStart="12dp"
        android:layout_toEndOf="@id/ivProfile"
        android:text="Kavya Mehta"
        android:textSize="18sp"
        android:textStyle="bold" />

    <TextView
        android:id="@+id/tvRole"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_below="@id/tvUsername"
        android:layout_alignStart="@id/tvUsername"
        android:text="MCA Semester 3" />

    <Button
        android:id="@+id/btnLogout"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_alignParentBottom="true"
        android:text="Logout" />
</RelativeLayout>
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** `LinearLayout` is super quick for simple vertical forms and proportional button rows; `RelativeLayout` avoids extra nested boxes by placing items directly beside photos or stuck to bottom walls.
- **Disadvantages:** Putting too many nested weighted `LinearLayout`s slows down screen drawing; `RelativeLayout` crashes if two views try to reference each other in a loop.
- **Applications:** Registration pages, profile cards, navigation drawers, equal-split buttons.

---

### 6. Exam Memory Hook
- **Weight Trick:** When sharing width horizontally with `layout_weight="1"`, set `layout_width="0dp"`!
- **4 `LinearLayout` Words:** `orientation`, `layout_weight`, `weightSum`, `gravity`/`layout_gravity`.
- **4 `RelativeLayout` Words:** `layout_below`, `layout_toEndOf`, `layout_alignParentBottom`, `layout_centerInParent`.
- Every Layout inherits from **`ViewGroup`**.""",
        "examTip": "Name 5+ layout types, highlight **4 exact XML properties** (`orientation`, `layout_weight`, `layout_below`, `layout_alignParentBottom`), and write clean XML snippets.",
    },
    {
        "id": "mad-04",
        "unitNumber": 2,
        "topics": ["Intents & Broadcast Receivers"],
        "coreRelevance": 13,
        "primaryQuestion": "What is an Intent? Explain the types of Intents and how Intents and Broadcast Receivers work together to broadcast and receive events with examples.",
        "sources": [
            ("Winter 2025", "Q.2 (a)"),
            ("Summer 2026", "Q.5 (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
An **Intent** (`android.content.Intent`) is a **message object** in Android used to ask another app component (`Activity`, `Service`, or `BroadcastReceiver`) to perform an action and carry data along with it. Think of an **Intent as a restaurant waiter** carrying an order from one screen to another, while a **BroadcastReceiver** acts like a **school announcement speaker**, listening automatically whenever Android or an app announces an event (`onReceive()`).

---

### 2. Detailed Explanation

#### Types of Intents in Android
1. **Explicit Intent (Exact Target Named):**
   - Names the **exact target class** (`DashboardActivity.class`) to open.
   - Used inside your **own app** when you already know the exact screen class name (e.g., jumping from Login to Dashboard and sending `"user_name"` via `putExtra()`).
2. **Implicit Intent (Just Describe the Job):**
   - Does **not** name a class; instead states a general **Action** (like `Intent.ACTION_VIEW`, `Intent.ACTION_SEND`, `Intent.ACTION_DIAL`) plus data like a website link.
   - Android checks `<intent-filter>` tags across installed apps and opens the matching app (or asks the user: *"Open with Chrome or Firefox?"*).
3. **Broadcast Intent Types (Used with `BroadcastReceiver`):**
   - **Normal Broadcast (`sendBroadcast()`):** Sent out to all listening apps at the same time in any order.
   - **Ordered Broadcast (`sendOrderedBroadcast()`):** Delivered one receiver at a time by `android:priority`, letting higher-priority apps stop or edit the broadcast.

#### How Intents & Broadcast Receivers Work Together (4 Steps)
1. **Event Happens:** Either the Android OS (e.g., Low Battery, Airplane Mode toggled, SMS arrived) or your app creates an `Intent` with a named Action string.
2. **Send Announcement:** The sender calls `sendBroadcast(intent)`.
3. **Match Filter (`IntentFilter`):** Receivers subscribe using an `IntentFilter`—either written inside `AndroidManifest.xml` OR registered dynamically in Java using `registerReceiver(receiver, filter)` (required by Android 8.0+ for most system broadcasts).
4. **React Immediately (`onReceive()`):** When the action name matches, Android calls `onReceive(Context, Intent)` automatically!

#### Explicit vs. Implicit Intent Comparison
| Point | Explicit Intent | Implicit Intent |
|---|---|---|
| **Target Screen Named?** | **Yes** (`DashboardActivity.class`) | **No** (just names an Action like `ACTION_VIEW`) |
| **Usually Used Where?** | Jumping between screens inside **your own app** | Calling **other apps** (Browser, Maps, Dialer) |
| **Needs `<intent-filter>`?** | Not needed | Yes (target app declares it can handle that Action) |
| **Quick Code** | `new Intent(this, HomeActivity.class)` | `new Intent(Intent.ACTION_VIEW, Uri.parse(...))` |

---

### 3. Visual Broadcast Event Flow Diagram

```text
[Sender App or Android OS]
  Intent i = new Intent("com.example.ACTION_ORDER_SHIPPED");
  i.putExtra("order_id", "#ORD-708");
  sendBroadcast(i);
           |
           v
+-----------------------------------+
| Android Broadcast System          |
| Checks matching IntentFilters     |
+----------------+------------------+
                 |
      +----------+----------+
      | Matches             | Matches
      v                     v
+------------------+  +------------------+
| App Receiver 1   |  | App Receiver 2   |
| onReceive(ctx,i) |  | onReceive(ctx,i) |
+------------------+  +------------------+
```

---

### 4. Step-by-Step Worked Examples

#### Part A: Explicit & Implicit Intents (`MainActivity.java`)
```java
// 1. Explicit Intent: Move to Dashboard screen & pass name
Intent explicitIntent = new Intent(MainActivity.this, DashboardActivity.class);
explicitIntent.putExtra("user_name", "Riya Shah");
startActivity(explicitIntent);

// 2. Implicit Intent: Ask Android to open a web link in a Browser
Intent webIntent = new Intent(Intent.ACTION_VIEW, Uri.parse("https://www.gtu.ac.in"));
startActivity(webIntent);
```

#### Part B: Sending & Receiving a Broadcast Event
**Step 1: Create `OrderStatusReceiver.java`**
```java
public class OrderStatusReceiver extends BroadcastReceiver {
    public static final String ACTION_ORDER_SHIPPED = "com.example.ACTION_ORDER_SHIPPED";

    @Override
    public void onReceive(Context context, Intent intent) {
        if (ACTION_ORDER_SHIPPED.equals(intent.getAction())) {
            String orderId = intent.getStringExtra("order_id");
            Toast.makeText(context, "Order " + orderId + " Shipped!", Toast.LENGTH_LONG).show();
        }
    }
}
```

**Step 2: Register, Send, and Unregister Safely inside `MainActivity.java`**
```java
private OrderStatusReceiver receiver = new OrderStatusReceiver();

@Override
protected void onStart() {
    super.onStart();
    IntentFilter filter = new IntentFilter(OrderStatusReceiver.ACTION_ORDER_SHIPPED);
    registerReceiver(receiver, filter, Context.RECEIVER_NOT_EXPORTED);
}

public void notifyOrderShipped() {
    Intent broadcastIntent = new Intent(OrderStatusReceiver.ACTION_ORDER_SHIPPED);
    broadcastIntent.setPackage(getPackageName());
    broadcastIntent.putExtra("order_id", "#ORD-708");
    sendBroadcast(broadcastIntent);
}

@Override
protected void onStop() {
    super.onStop();
    unregisterReceiver(receiver); // Always unregister to stop memory leaks!
}
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Apps share features cleanly (no need to build your own browser or dialer!), and receivers wake up automatically on system events without endless battery-draining loops.
- **Disadvantages:** Public broadcasts can expose extra data unless locked with `setPackage()` / `RECEIVER_NOT_EXPORTED`; Android 8+ blocks most static manifest broadcasts to save battery.
- **Applications:** Screen navigation, "Share via WhatsApp" menus, auto-reading OTP SMS, network offline/online detectors.

---

### 6. Exam Memory Hook
- **Explicit vs Implicit:** **Explicit** = exact class named; **Implicit** = general action (`ACTION_VIEW`), Android chooses app.
- **3-Step Broadcast Chain:** `sendBroadcast(intent)` -> `IntentFilter` matches -> `BroadcastReceiver.onReceive(context, intent)`.
- Always call `unregisterReceiver()` in `onStop()`/`onDestroy()`!""",
        "examTip": "Cover **Explicit vs Implicit Intents** with Java code, then trace **`sendBroadcast()` -> `IntentFilter` -> `BroadcastReceiver.onReceive()`**.",
    },
    {
        "id": "mad-05",
        "unitNumber": 1,
        "topics": ["Android SDK & Platform Features"],
        "coreRelevance": 12,
        "primaryQuestion": "What is Android? List Android versions, Android SDK features, and key platform features in detail.",
        "sources": [
            ("Winter 2025", "Q.2 (b)"),
            ("Summer 2026", "Q.1 (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Android** is a free, open-source mobile operating system built on top of the **Linux kernel**, designed for phones, tablets, smartwatches, TVs, and cars. Created by Android Inc. and backed by Google and the **Open Handset Alliance (OHA)** since 2007–2008, Android runs apps cleanly using the **Android Runtime (ART)** and gives developers complete Java/Kotlin APIs inside the **Android SDK**.

---

### 2. Detailed Explanation

#### 8 Key Android Platform Features
1. **Open Source (`AOSP`):** Phone makers (Samsung, Xiaomi, Google) and developers can view and adapt the OS code freely under the Apache license.
2. **Strong Security & Private App Space:** Every installed app gets its own private Linux User ID and folder so one app cannot peek into another app's files without permission (`CAMERA`, `LOCATION`).
3. **Full Network & Wireless Support:** Built-in tools for 4G/5G cellular, Wi-Fi Direct, Bluetooth, NFC tap-to-pay, and USB.
4. **Built-in SQLite & Storage:** Stores local tables offline with **SQLite**, quick settings with `SharedPreferences`, and media via files.
5. **Rich Camera, Sound & Sensors:** Ready APIs for Camera, MP3/MP4 video, GPS maps, fingerprint login, and motion sensors.
6. **Flexible Screens (`dp` / `sp`):** Layouts auto-fit tiny watches, phones, foldables, and giant tablets cleanly.
7. **Messaging & Rich Notifications:** Handles SMS/MMS, Firebase push alerts, and status-bar notifications.
8. **4 Standard App Building Blocks:** Apps combine **Activities**, **Services**, **Broadcast Receivers**, and **Content Providers** wired by **Intents**.

#### 6 Key Android SDK Tools & Features
1. **Android Studio & Visual Layout Editor:** Drag-and-drop XML screen builder showing live previews across phone sizes and Dark Mode.
2. **Gradle Build Tool:** Downloads libraries automatically, compiles code, shrinks unused code (`R8`/`ProGuard`), and builds `.apk` / `.aab` packages.
3. **ADB (`Android Debug Bridge`):** Command-line tool to install apps onto phones, copy files, and watch live `logcat` errors.
4. **AVD Emulator:** Virtual phone simulator on your PC letting you test Android 10–15, fake GPS locations, and test incoming calls without extra phones.
5. **Android Jetpack Libraries:** Modern helper kits (`Room`, `WorkManager`, `CameraX`, `Navigation`) that save hours of boilerplate coding.
6. **Android Profiler:** Live dashboard showing CPU spikes, RAM leaks, network traffic, and battery drain.

---

### 3. Android Versions & 5-Layer Architecture

| Release Name | Version | API Level | Famous Milestone Feature |
|---|---|---|---|
| **Cupcake** | Android 1.5 | API 3 | First dessert name; on-screen keyboard & widgets |
| **KitKat** | Android 4.4 | API 19 | Early ART runtime & smooth running on low-RAM phones |
| **Oreo** | Android 8.0 | API 26 | Mandatory `NotificationChannel` & background battery limits |
| **Android 10** | Android 10.0 | API 29 | System-wide Dark Mode & swipe gesture navigation |
| **Android 13 (Tiramisu)** | Android 13.0 | API 33 | User permission prompt needed for notifications (`POST_NOTIFICATIONS`) |
| **Android 14** | Android 14.0 | API 34 | Stronger background/foreground service declarations |
| **Android 15** | Android 15.0 | API 35 | Edge-to-edge full-screen look & Private Space lock |

#### 5-Layer Android Stack (Top to Bottom)
```text
+--------------------------------------------------------------------+
| 5. System & User Apps (Dialer, Camera, WhatsApp, Your Apps)        |
+--------------------------------------------------------------------+
| 4. Java / Kotlin Framework (ActivityManager, NotificationMgr, Views)|
+--------------------------------------------------------------------+
| 3. Native C/C++ Libraries (SQLite, OpenGL) + Android Runtime (ART) |
+--------------------------------------------------------------------+
| 2. HAL - Hardware Abstraction Layer (Camera, Audio, BT Bridges)    |
+--------------------------------------------------------------------+
| 1. Linux Kernel (Memory/CPU Control, Security Sandbox, Drivers)    |
+--------------------------------------------------------------------+
```

---

### 4. Step-by-Step Worked Example (SDK Tools in Action)
1. **Set SDK Versions in `app/build.gradle`:** Set `compileSdk 35`, `minSdk 24` (runs on older Android 7+), and `targetSdk 35`.
2. **Build Debug App with Gradle:**
   ```bash
   ./gradlew assembleDebug
   ```
3. **Install onto Phone via ADB:**
   ```bash
   adb devices
   adb install app/build/outputs/apk/debug/app-debug.apk
   ```
4. **Watch Live Logs in Logcat:**
   ```bash
   adb logcat -s LifecycleDemo:D
   ```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Over 70% global smartphone share, open ecosystem, free dev tools, easy Play Store or direct `.apk` installs.
- **Disadvantages:** Thousands of different screen sizes and custom phone brands make extra multi-device testing necessary.
- **Applications:** Smartphones, Smart TVs, Smartwatches (`Wear OS`), Car displays (`Android Auto`), and store billing tablets.

---

### 6. Exam Memory Hook
- **1-Line Definition:** **Android** = Open-source **Linux Kernel + ART Runtime + Java/Kotlin Framework** by Google & **OHA**.
- **5 Layers (Top -> Down):** Apps -> Framework -> Native C/C++ & ART -> HAL -> Linux Kernel.
- **Recent Versions:** **Android 8 (API 26)**, **10 (API 29)**, **13 (API 33)**, **14 (API 34)**, **15 (API 35)**.
- **4 Top SDK Tools:** **Gradle**, **ADB**, **AVD Emulator**, **Android Profiler**.""",
        "examTip": "Include a clean definition (**Linux kernel + ART**), recent **Android versions with API numbers**, **platform features**, and **SDK tools (ADB, AVD, Gradle)**.",
    },
    {
        "id": "mad-06",
        "unitNumber": 3,
        "topics": ["SharedPreferences vs. File Storage"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain SharedPreferences in Android and when it is more suitable than internal/external storage. Write code to store and retrieve data using SharedPreferences.",
        "sources": [
            ("Winter 2025", "Q.3 (a)"),
            ("Summer 2026", "Q.3 (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**`SharedPreferences`** is a simple built-in Android storage tool that saves small bits of data as **key–value pairs** inside a private XML file at `/data/data/<package>/shared_prefs/<name>.xml`. It is made specifically for remembering lightweight user settings, switches, and login status even after the user closes the app.

---

### 2. Detailed Explanation

#### How `SharedPreferences` Works Step-by-Step
1. **Open the Preference File:**
   - Call `getSharedPreferences("AppPrefs", Context.MODE_PRIVATE)` to open a named settings file shared across the whole app (`MODE_PRIVATE` locks it so other apps cannot peek!).
2. **Edit & Save Values (`SharedPreferences.Editor`):**
   - Call `prefs.edit()`, add simple values via `putString()`, `putBoolean()`, `putInt()`, or delete with `remove(key)` / `clear()`.
3. **Save to Disk (`apply()` vs. `commit()`):**
   - **`editor.apply()` (Best Choice):** Saves in memory right away and writes to phone storage **in the background** (smooth, no screen freeze!).
   - **`editor.commit()`:** Writes to disk **right now on the spot** (waits until finished and returns `true`/`false`).
4. **Read Values Back:** Call `prefs.getString("username", "Guest")` or `prefs.getBoolean("dark_mode", false)`—providing a safe backup default value if nothing was saved yet!

#### When `SharedPreferences` Is Better Than Internal or External Storage
- **Small Settings & Flags:** Perfect for Dark Mode ON/OFF, `"isLoggedIn = true"`, notification toggles, font size, or game high scores—where creating full text files (`FileOutputStream`) or SQLite tables would be pointless extra work!
- **Fast Quick Lookup:** Android caches `SharedPreferences` in memory, making reading `"username"` much faster than opening and parsing a whole file from Internal Storage.
- **Zero Permission Popups:** Works completely inside your app's private area without asking the user for storage permissions (unlike External Storage).

---

### 3. Comparison: SharedPreferences vs. Internal vs. External Storage

| Feature | `SharedPreferences` | Internal File Storage | External Storage |
|---|---|---|---|
| **Data Format** | Simple Key–Value pairs (`XML`) | Whole text, JSON, or binary files | Big photos, videos, PDFs, downloads |
| **Best Size** | Very tiny (bytes / KBs) | Medium (KBs / MBs) | Very big (MBs / GBs) |
| **Access Tool** | `getSharedPreferences()`, `Editor` | `openFileOutput()`, `openFileInput()` | `MediaStore` / File Picker |
| **Privacy** | Private to your app (`MODE_PRIVATE`) | Private to your app | Visible to user & other apps |
| **Permission Needed?** | **No** | **No** | Yes (Media permissions on modern OS) |
| **Best Example** | Login flag, Dark theme, Sound ON/OFF | Cached logs, offline notes file | Camera photos, downloaded PDFs |

---

### 4. Step-by-Step Worked Example (Save & Read Settings)

```java
package com.example.prefsdemo;

import android.content.Context;
import android.content.SharedPreferences;
import android.os.Bundle;
import android.widget.Button;
import android.widget.EditText;
import android.widget.Switch;
import android.widget.TextView;
import android.widget.Toast;
import androidx.appcompat.app.AppCompatActivity;

public class SettingsActivity extends AppCompatActivity {

    private static final String PREF_NAME = "UserSettingsPrefs";
    private static final String KEY_USERNAME = "username";
    private static final String KEY_DARK_MODE = "dark_mode";

    private SharedPreferences sharedPreferences;
    private EditText etUsername;
    private Switch switchDarkMode;
    private TextView tvStatus;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_settings);

        etUsername = findViewById(R.id.etUsername);
        switchDarkMode = findViewById(R.id.switchDarkMode);
        tvStatus = findViewById(R.id.tvStatus);
        Button btnSave = findViewById(R.id.btnSave);

        // 1. Open SharedPreferences safely in MODE_PRIVATE
        sharedPreferences = getSharedPreferences(PREF_NAME, Context.MODE_PRIVATE);

        // 2. Load previously saved settings as soon as screen opens
        loadSavedSettings();

        // 3. Save new values when user clicks Save
        btnSave.setOnClickListener(v -> saveSettings());
    }

    private void saveSettings() {
        String name = etUsername.getText().toString().trim();
        boolean isDark = switchDarkMode.isChecked();

        // Write with Editor and apply() asynchronously
        SharedPreferences.Editor editor = sharedPreferences.edit();
        editor.putString(KEY_USERNAME, name);
        editor.putBoolean(KEY_DARK_MODE, isDark);
        editor.apply();

        Toast.makeText(this, "Settings Saved!", Toast.LENGTH_SHORT).show();
        loadSavedSettings();
    }

    private void loadSavedSettings() {
        // Read values with safe defaults if nothing was saved yet
        String savedName = sharedPreferences.getString(KEY_USERNAME, "Guest User");
        boolean isDark = sharedPreferences.getBoolean(KEY_DARK_MODE, false);

        etUsername.setText(savedName);
        switchDarkMode.setChecked(isDark);
        tvStatus.setText("User: " + savedName + " | Dark Mode: " + isDark);
    }
}
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Very few lines of code, fast memory caching, safe built-in defaults, and optional encryption (`EncryptedSharedPreferences`) for tokens.
- **Disadvantages:** Slows app startup if misused to dump giant JSON lists; plain XML is not meant for thousands of records (use SQLite for tables!).
- **Applications:** *"Remember me"* login checks, Dark/Light mode, language choice, game sound toggle, highest score.

---

### 6. Exam Memory Hook
- **Save Sequence:** `getSharedPreferences(NAME, MODE_PRIVATE)` -> `.edit()` -> `.putString/.putBoolean` -> `.apply()`.
- **`apply()` vs `commit()`:** **`apply()`** = runs quietly in background (faster); **`commit()`** = waits on main thread and returns boolean.
- **Golden Rule:** Tiny switches/flags -> **SharedPreferences**; Big files/media -> **Internal/External Storage**; Multi-row tables -> **SQLite**!""",
        "examTip": "Highlight **`MODE_PRIVATE`**, **`SharedPreferences.Editor`**, **`apply()` (async) vs `commit()` (sync)**, and why it beats file storage for small flags.",
    },
    {
        "id": "mad-07",
        "unitNumber": 4,
        "topics": ["Action Bar & Menus (Options, Context, Popup)"],
        "coreRelevance": 13,
        "primaryQuestion": "List the types of Menus in Android and explain how to implement and handle menu events (including a scenario such as the DailyDiary app with Create/Edit/Delete options).",
        "sources": [
            ("Winter 2025", "Q.4 (a)"),
            ("Summer 2026", "Q.4 OR (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
A **Menu** in Android is a clean drop-down or toolbar group of action buttons that keeps secondary tasks tidy instead of overcrowding the main screen with dozens of buttons. Android menus are usually written neatly in XML files inside `res/menu/` and loaded into the **Action Bar**, long-press popups, or anchored dropdowns.

---

### 2. Detailed Explanation

#### The 3 Types of Menus in Android
1. **Options Menu (Top App Bar / Overflow Menu):**
   - The main top toolbar menu for a screen. Important icons show directly at the top (`app:showAsAction="ifRoom"`), while extra items tuck neatly inside the three-dot (`⋮`) menu (`showAsAction="never"`).
   - Uses `onCreateOptionsMenu()` + `onOptionsItemSelected()`.
2. **Context Menu (Long-Press Menu):**
   - Pops up when the user **presses and holds (long-press)** on a specific item (like holding down one diary entry to Edit or Delete it).
   - Uses `registerForContextMenu(view)`, `onCreateContextMenu()`, + `onContextItemSelected()`.
3. **Popup Menu:**
   - A small vertical menu stuck directly **beside a tapped button or icon** (like clicking `⋮` next to one card), closing automatically if you tap outside.
   - Created in Java via `new PopupMenu(context, anchorButton)`.

#### DailyDiary App Scenario: Which Menu Should We Pick?
- **Problem:** *"DailyDiary app needs 'Create Notes', 'Edit Notes', and 'Delete Notes' options."*
- **Best Menu Pick & Why:**
  - **Options Menu** (paired optionally with **Context Menu** on note rows!) is best here because `"Create Notes"` is a **main global screen action** needed from anywhere—putting a `+` icon right in the top Action Bar (`showAsAction="ifRoom"`) makes starting a new diary entry one quick tap away, while `"Edit Notes"` and `"Delete Notes"` sit cleanly inside the top bar or three-dot menu (or appear when long-pressing a note via Context Menu).

---

### 3. Quick Comparison Table of the 3 Menu Types

| Point | Options Menu | Context Menu | Popup Menu |
|---|---|---|---|
| **How User Opens It** | Tap top Action Bar icon or `⋮` dots | **Long-press** on a view or list row | Normal **tap** on an anchor button |
| **Best Used For** | Screen-wide jobs (Create, Search, Settings) | Item-specific jobs (Edit/Delete selected note) | Small menu tied to one card/button |
| **Java Callback Pair** | `onCreateOptionsMenu()` + `onOptionsItemSelected()` | `onCreateContextMenu()` + `onContextItemSelected()` | `PopupMenu` + `setOnMenuItemClickListener()` |

---

### 4. Step-by-Step Worked Example (`DailyDiary` Menu)

#### Step 1: Create `res/menu/menu_diary.xml`
```xml
<?xml version="1.0" encoding="utf-8"?>
<menu xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto">

    <item
        android:id="@+id/action_create_note"
        android:icon="@android:drawable/ic_menu_add"
        android:title="Create Notes"
        app:showAsAction="ifRoom" />

    <item
        android:id="@+id/action_edit_note"
        android:icon="@android:drawable/ic_menu_edit"
        android:title="Edit Notes"
        app:showAsAction="never" />

    <item
        android:id="@+id/action_delete_note"
        android:icon="@android:drawable/ic_menu_delete"
        android:title="Delete Notes"
        app:showAsAction="never" />
</menu>
```

#### Step 2: Load Menu & Handle Taps in `DiaryActivity.java`
```java
package com.example.dailydiary;

import android.os.Bundle;
import android.view.ContextMenu;
import android.view.Menu;
import android.view.MenuItem;
import android.view.View;
import android.widget.ListView;
import android.widget.Toast;
import androidx.annotation.NonNull;
import androidx.appcompat.app.AppCompatActivity;

public class DiaryActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_diary);

        // Optional: also enable long-press Context Menu on diary list
        ListView lvNotes = findViewById(R.id.lvNotes);
        registerForContextMenu(lvNotes);
    }

    // 1. Show Options Menu in Top Action Bar
    @Override
    public boolean onCreateOptionsMenu(Menu menu) {
        getMenuInflater().inflate(R.menu.menu_diary, menu);
        return true;
    }

    // 2. React when user taps Create, Edit, or Delete
    @Override
    public boolean onOptionsItemSelected(@NonNull MenuItem item) {
        int id = item.getItemId();
        if (id == R.id.action_create_note) {
            Toast.makeText(this, "Creating new diary note...", Toast.LENGTH_SHORT).show();
            return true;
        } else if (id == R.id.action_edit_note) {
            Toast.makeText(this, "Editing note...", Toast.LENGTH_SHORT).show();
            return true;
        } else if (id == R.id.action_delete_note) {
            Toast.makeText(this, "Deleting note...", Toast.LENGTH_SHORT).show();
            return true;
        }
        return super.onOptionsItemSelected(item);
    }

    // Optional: Context Menu methods on long-press
    @Override
    public void onCreateContextMenu(ContextMenu menu, View v, ContextMenu.ContextMenuInfo info) {
        super.onCreateContextMenu(menu, v, info);
        getMenuInflater().inflate(R.menu.menu_diary, menu);
    }

    @Override
    public boolean onContextItemSelected(@NonNull MenuItem item) {
        if (item.getItemId() == R.id.action_delete_note) {
            Toast.makeText(this, "Deleted via Context Menu", Toast.LENGTH_SHORT).show();
            return true;
        }
        return super.onContextItemSelected(item);
    }
}
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Keeps screens uncluttered, writes menus cleanly in reusable XML files, and turns top commands into quick Action Bar icons with `showAsAction="ifRoom"`.
- **Disadvantages:** Items tucked inside the `⋮` overflow menu take one extra tap for users to discover.
- **Applications:** Notes/Diary apps (`Create`, `Edit`, `Delete`), WhatsApp long-press message actions, YouTube video speed/quality popup menus.

---

### 6. Exam Memory Hook
- **3 Menu Types:** **Options** (Top bar), **Context** (Long-press), **Popup** (Tied to one button).
- **Method Pairs:**
  - Options: `onCreateOptionsMenu()` + `onOptionsItemSelected()`
  - Context: `registerForContextMenu()` + `onCreateContextMenu()` + `onContextItemSelected()`
- **Return Rule:** Return **`true`** once you handle an item click!""",
        "examTip": "List all 3 menu types (**Options, Context, Popup**) and the exact callback pairs: **`onCreateOptionsMenu` + `onOptionsItemSelected`**.",
    },
    {
        "id": "mad-08",
        "unitNumber": 4,
        "topics": ["Dialogs (AlertDialog) & Toasts"],
        "coreRelevance": 13,
        "primaryQuestion": "What is the use of Dialogs in Android? Discuss types of dialogs and show how to implement an Account Deletion Confirmation AlertDialog with a Toast message.",
        "sources": [
            ("Winter 2025", "Q.4 OR (b)"),
            ("Summer 2026", "Q.4 OR (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
A **Dialog** (`android.app.Dialog`) is a small popup window that appears over the current screen to ask the user a quick question, warn them before a risky action, or collect a quick choice **without leaving the current screen**. Unlike a quick **Toast** banner that disappears by itself, a Dialog pauses and waits for the user to tap a button (`Yes` / `No`).

---

### 2. Detailed Explanation

#### Why Apps Use Dialogs
- **Stops Accidental Mistakes:** Asks *"Are you sure?"* before permanently deleting an account, clearing files, or logging out.
- **Quick Choices Without Opening a New Screen:** Lets users pick a date, time, or language cleanly right on top of the current page.

#### 5 Common Dialog Types in Android
1. **`AlertDialog` (`androidx.appcompat.app.AlertDialog`):**
   - Classic popup box with a **Title**, **Message** (or list), optional **Icon**, and up to 3 buttons: **Positive** (`Yes`/`OK`), **Negative** (`No`/`Cancel`), and **Neutral** (`Later`).
2. **`DatePickerDialog`:**
   - Ready-made calendar popup so users can pick a birthday or booking date cleanly.
3. **`TimePickerDialog`:**
   - Ready-made clock popup to pick an hour and minute for alarms or reminders.
4. **Custom Dialog (`Dialog` / `DialogFragment` / `BottomSheetDialog`):**
   - Lets you show your own custom XML design inside a popup (such as a 5-star app rating box or promo card).
5. **`ProgressDialog` *(Old / Deprecated)*:**
   - Used in older apps for loading spinners; replaced today by placing a normal **`ProgressBar`** on the screen so the app doesn't lock up.

#### Account Deletion Scenario: Which Dialog Fits Best?
- **Best Pick:** **`AlertDialog`** is ideal because deleting an account is permanent—so the user needs a clear warning message, bold **`"Yes"`** and **`"No"`** choice buttons, and immediate `Toast` confirmation feedback!

---

### 3. Visual Sketch & Dialog Comparison Table

```text
+--------------------------------------------------+
| [!]  Delete Account            <-- Icon & Title  |
+--------------------------------------------------+
| Are you sure you want to       <-- Message       |
| permanently delete your account?                 |
|                                                  |
|                 [ NO ]      [ YES ]              |
|             (Negative)    (Positive)             |
+------------------+------------+------------------+
                   |            |
                   v            v
          dialog.dismiss()   Delete Account +
                             Toast("Account deleted successfully.")
```

| Popup Type | Needs User Tap? | Best Used For |
|---|---|---|
| **`AlertDialog`** | Yes (Yes/No buttons) | Delete confirmations, exit warnings, error alerts |
| **`DatePickerDialog` / `TimePickerDialog`** | Yes (Calendar/Clock) | Date of birth, hotel check-in, alarm time |
| **Custom `Dialog`** | Yes (Custom layout) | Feedback star-rating popup, custom login box |
| **`Toast`** | **No** (Disappears automatically) | Quick feedback (*"Saved!"*, *"Account deleted!"*) |

---

### 4. Step-by-Step Worked Example (Account Deletion AlertDialog + Toast)

**Step 1:** Listen for taps on the `"Delete Account"` button.
**Step 2:** Set up `AlertDialog.Builder` with title, warning text, and `setCancelable(false)` so tapping outside won't close it accidentally.
**Step 3:** On **`setPositiveButton("Yes", ...)`**, run deletion and show `Toast.makeText(..., "Account deleted successfully.", Toast.LENGTH_SHORT).show()`.
**Step 4:** On **`setNegativeButton("No", ...)`**, simply call `dialog.dismiss()`.

```java
package com.example.accountapp;

import android.os.Bundle;
import android.widget.Button;
import android.widget.Toast;
import androidx.appcompat.app.AlertDialog;
import androidx.appcompat.app.AppCompatActivity;

public class ProfileSettingsActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_profile_settings);

        Button btnDeleteAccount = findViewById(R.id.btnDeleteAccount);
        btnDeleteAccount.setOnClickListener(v -> showDeleteConfirmationDialog());
    }

    private void showDeleteConfirmationDialog() {
        AlertDialog.Builder builder = new AlertDialog.Builder(this);
        builder.setTitle("Delete Account");
        builder.setMessage("Are you sure you want to delete your account? You cannot undo this.");
        builder.setIcon(android.R.drawable.ic_dialog_alert);
        builder.setCancelable(false);

        // If user clicks "Yes": delete account and show Toast message
        builder.setPositiveButton("Yes", (dialog, which) -> {
            performAccountDeletion();
            Toast.makeText(
                    ProfileSettingsActivity.this,
                    "Account deleted successfully.",
                    Toast.LENGTH_SHORT
            ).show();
        });

        // If user clicks "No": simply close the dialog
        builder.setNegativeButton("No", (dialog, which) -> dialog.dismiss());

        AlertDialog dialog = builder.create();
        dialog.show();
    }

    private void performAccountDeletion() {
        // Delete user session or call API
    }
}
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Keeps users on the same screen, stops costly accidental deletes, and automatically follows your app's Light/Dark theme.
- **Disadvantages:** Using too many popups annoys users; also rotating the phone while a raw `AlertDialog` is open can close it unless wrapped inside a **`DialogFragment`**.
- **Applications:** Account deletion alerts, logout prompts, birthday DatePickers, alarm TimePickers.

---

### 6. Exam Memory Hook
- **Builder Chain:** `new AlertDialog.Builder(this).setTitle(...).setMessage(...).setPositiveButton("Yes", ...).setNegativeButton("No", ...).show()`.
- **Toast Line:** `Toast.makeText(context, "Message", Toast.LENGTH_SHORT).show();` *(Never forget `.show()`!)*.
- **3 Button Roles:** **Positive** (`Yes`), **Negative** (`No`), **Neutral** (`Later`).""",
        "examTip": "Include `AlertDialog.Builder`, `setPositiveButton(\"Yes\", ...)` showing `Toast.makeText(...).show()`, and `setNegativeButton(\"No\", dialog.dismiss())`.",
    },
    {
        "id": "mad-09",
        "unitNumber": 5,
        "topics": ["TelephonyManager & SmsManager"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain TelephonyManager and SmsManager in Android with their important methods and complete code to send an SMS.",
        "sources": [
            ("Winter 2025", "Q.4 (b)"),
            ("Winter 2025", "Q.5 (b)"),
            ("Summer 2026", "Q.5 (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
Android's **Telephony Library** (`android.telephony`) gives apps protected tools to check SIM and cellular network info, monitor calls, and send or read text messages (SMS). Its two main classes are **`TelephonyManager`** (for reading carrier, SIM, and call info) and **`SmsManager`** (for sending text or multi-part SMS messages directly through the mobile carrier network).

---

### 2. Detailed Explanation

#### Hardware Needed for Phone & SMS Features
To work, the phone needs: (1) a **Cellular Modem** (for 3G/4G/5G radio signals), (2) a **SIM Card** (identifying the user and mobile plan), (3) **Antennas**, and (4) **SMSC** support inside the modem to deliver texts.

#### `TelephonyManager` (`android.telephony.TelephonyManager`)
Get it using `(TelephonyManager) getSystemService(Context.TELEPHONY_SERVICE)`. Used for **checking phone/network details** (needs `READ_PHONE_STATE` permission):
1. **`getSimOperatorName()`:** Returns your mobile carrier name (like `"Jio"`, `"Airtel"`).
2. **`getNetworkCountryIso()`:** Returns the 2-letter country code of the mobile tower (`"in"`, `"us"`).
3. **`getSimState()`:** Checks if the SIM card is ready (`SIM_STATE_READY`, `SIM_STATE_ABSENT`).
4. **`isNetworkRoaming()`:** Returns `true` if the phone is roaming outside its home area.
5. **`getPhoneType()` / `getCallState()`:** Checks network type (`GSM`/`CDMA`) and whether a call is currently ringing, active (`OFFHOOK`), or idle.

#### `SmsManager` (`android.telephony.SmsManager`)
Get it using `SmsManager.getDefault()` (or `getSystemService(SmsManager.class)` on Android 12+). Needs runtime permission **`SEND_SMS`**:
1. **`sendTextMessage(destAddr, scAddr, text, sentIntent, deliveryIntent)`:** Sends a normal SMS (up to 160 letters). Pass `null` for `scAddr` to use the default carrier SMSC automatically.
2. **`divideMessage(String text)`:** Splits a long message (> 160 letters) into smaller numbered SMS parts.
3. **`sendMultipartTextMessage(...)`:** Sends long split messages cleanly as one joined text.
4. **`sendDataMessage(...)`:** Sends raw binary data bytes to a specific port (used for IoT devices).

---

### 3. Visual SMS Flow & SMS vs. MMS Table

```text
[Your App] ---> [SmsManager.sendTextMessage()] ---> [Android Radio Layer] ---> [Modem & SIM] ---> [Carrier SMSC] ---> [Receiver Phone]
```

| Feature | SMS (`SmsManager`) | MMS (Multimedia Message) |
|---|---|---|
| **What It Sends** | Text only (160 letters per part) | Text + Photos, Audio, Video |
| **Network Used** | Carrier **SMSC** (works without mobile data) | **MMSC** (needs active Mobile Data / APN) |
| **Android API** | `SmsManager` / Intents | System Messaging App / Content Providers |

---

### 4. Step-by-Step Worked Example (Read Carrier + Send SMS)

#### Step 1: Add Permissions in `AndroidManifest.xml`
```xml
<uses-feature android:name="android.hardware.telephony" android:required="false" />
<uses-permission android:name="android.permission.SEND_SMS" />
<uses-permission android:name="android.permission.READ_PHONE_STATE" />
```

#### Step 2: Check Runtime Permission, Read Carrier Info & Send SMS in Java
```java
package com.example.smsdemo;

import android.Manifest;
import android.content.Context;
import android.content.pm.PackageManager;
import android.os.Build;
import android.os.Bundle;
import android.telephony.SmsManager;
import android.telephony.TelephonyManager;
import android.widget.Button;
import android.widget.EditText;
import android.widget.TextView;
import android.widget.Toast;
import androidx.annotation.NonNull;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.app.ActivityCompat;
import androidx.core.content.ContextCompat;
import java.util.ArrayList;

public class SmsActivity extends AppCompatActivity {

    private static final int REQ_SMS_CODE = 101;
    private EditText etPhone, etMessage;
    private TextView tvCarrierInfo;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_sms);

        etPhone = findViewById(R.id.etPhone);
        etMessage = findViewById(R.id.etMessage);
        tvCarrierInfo = findViewById(R.id.tvCarrierInfo);
        Button btnSendSms = findViewById(R.id.btnSendSms);

        displayTelephonyInfo();

        btnSendSms.setOnClickListener(v -> {
            if (ContextCompat.checkSelfPermission(this, Manifest.permission.SEND_SMS)
                    == PackageManager.PERMISSION_GRANTED) {
                sendUserSms();
            } else {
                ActivityCompat.requestPermissions(
                        this,
                        new String[]{Manifest.permission.SEND_SMS},
                        REQ_SMS_CODE
                );
            }
        });
    }

    private void displayTelephonyInfo() {
        TelephonyManager tm = (TelephonyManager) getSystemService(Context.TELEPHONY_SERVICE);
        if (tm != null) {
            String operator = tm.getSimOperatorName();
            String country = tm.getNetworkCountryIso();
            boolean roaming = tm.isNetworkRoaming();
            tvCarrierInfo.setText("Carrier: " + operator + " | Country: " + country.toUpperCase()
                    + " | Roaming: " + roaming);
        }
    }

    private void sendUserSms() {
        String phone = etPhone.getText().toString().trim();
        String message = etMessage.getText().toString().trim();

        if (phone.isEmpty() || message.isEmpty()) {
            Toast.makeText(this, "Enter valid phone and message", Toast.LENGTH_SHORT).show();
            return;
        }

        SmsManager smsManager = (Build.VERSION.SDK_INT >= Build.VERSION_CODES.S)
                ? getSystemService(SmsManager.class)
                : SmsManager.getDefault();

        if (message.length() > 160) {
            ArrayList<String> parts = smsManager.divideMessage(message);
            smsManager.sendMultipartTextMessage(phone, null, parts, null, null);
        } else {
            smsManager.sendTextMessage(phone, null, message, null, null);
        }
        Toast.makeText(this, "SMS sent successfully!", Toast.LENGTH_SHORT).show();
    }

    @Override
    public void onRequestPermissionsResult(int requestCode, @NonNull String[] permissions, @NonNull int[] grantResults) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults);
        if (requestCode == REQ_SMS_CODE && grantResults.length > 0
                && grantResults[0] == PackageManager.PERMISSION_GRANTED) {
            sendUserSms();
        } else {
            Toast.makeText(this, "SMS permission denied", Toast.LENGTH_SHORT).show();
        }
    }
}
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Works even with internet turned OFF, great for emergency SOS safety alerts.
- **Disadvantages:** Google Play rejects regular apps requesting `SEND_SMS` unless they are default messaging/emergency apps; sending SMS also uses user balance.
- **Applications:** SOS panic buttons, bank balance alert apps, Caller ID / spam blockers (`TelephonyManager` call state).

---

### 6. Exam Memory Hook
- **3 `TelephonyManager` Methods:** `getSimOperatorName()`, `getNetworkCountryIso()`, `isNetworkRoaming()`, `getSimState()`, `getCallState()`.
- **3 `SmsManager` Methods:** `sendTextMessage()`, `divideMessage()`, `sendMultipartTextMessage()`.
- **Permission Rule:** Put `SEND_SMS` in `AndroidManifest.xml` AND ask the user at runtime (`ActivityCompat.requestPermissions`).""",
        "examTip": "Telephony & SMS appeared **3 times**! Memorize 3+ methods each for `TelephonyManager` and `SmsManager`, plus the `SEND_SMS` runtime permission check.",
    },
    {
        "id": "mad-10",
        "unitNumber": 6,
        "topics": ["App Signing, Publishing & Distribution"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain the complete stages of signing, publishing, and distributing an Android application, along with potential challenges at each stage.",
        "sources": [
            ("Winter 2025", "Q.5 (a)"),
            ("Summer 2026", "Q.5 OR (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Signing, Publishing, and Distributing** an Android app are the final steps that turn finished code into a safe, trusted package (**`.aab` Android App Bundle** or **`.apk`**) and deliver it to users on the **Google Play Store** or other channels. Android requires every single app to carry a developer's **digital signature (Keystore)** so phones know the app is real and updates come from the same author.

---

### 2. Detailed Explanation of All 4 Release Stages

#### Stage 1: Clean Up & Build Release Package
- Turn off debug mode (`debuggable = false`), remove test `Log.d` printouts, and point API URLs to live servers.
- Set a unique `applicationId`, bump integer `versionCode` (e.g., `4`) so phones recognize a newer update, and update user-facing `versionName` (`"1.3.0"`).
- Turn on **R8 / ProGuard** shrinking in `build.gradle` to hide/obfuscate code and delete unused classes/images.
- Export as **Android App Bundle (`.aab`)** (required by Google Play since 2021 so users download tiny phone-specific APKs).

#### Stage 2: App Signing (Digital Keystore)
- Create a secret **Keystore file (`.jks`)** via Android Studio (`Build -> Generate Signed Bundle / APK`) containing your private signing key.
- Enroll in **Play App Signing**—Google holds the master App Signing Key safely in the cloud while you sign uploads with an Upload Key (if your laptop gets stolen, Google lets you reset the Upload Key!).

#### Stage 3: Publishing on Google Play Console
- Create a Play Console developer account, write the app description, upload HD icons, screenshots, privacy policy link, and fill out **Data Safety**, **Age Rating**, and **Target API** forms.
- Upload the signed `.aab` bundle and wait for Google's automated security scan and human **Policy Review**.

#### Stage 4: Testing Tracks & Controlled Distribution
- Roll out safely step-by-step instead of releasing to 100% of users on Day 1:
  1. **Internal Testing:** Fast testing for up to 100 team testers.
  2. **Closed / Open Beta:** Test on real user phones before public launch.
  3. **Production Staged Rollout:** Release to `5% -> 20% -> 50% -> 100%` of users while watching crash dashboards—or distribute via company private MDM stores or direct `.apk` downloads.

---

### 3. Visual Pipeline & Challenges Table

```text
[1. Build Release .aab] ---> [2. Sign with .jks Key] ---> [3. Play Console Review] ---> [4. Tracks & Rollout]
  R8 shrink, versionCode++    Play App Signing             Privacy & Data Safety        Internal -> Beta -> 5%..100%
```

| Stage | What You Do | Common Challenge & Easy Fix |
|---|---|---|
| **1. Release Build** | Turn on R8 shrinker & export `.aab` | **Problem:** R8 deletes Gson/Retrofit model fields causing crashes.<br>**Fix:** Keep models using `-keep` rules in `proguard-rules.pro`. |
| **2. App Signing** | Sign `.aab` with `.jks` keystore | **Problem:** Losing your old `.jks` key locks you out from updating legacy APKs.<br>**Fix:** Use **Play App Signing** + keep encrypted backup copies! |
| **3. Store Review** | Submit listing, privacy & `.aab` | **Problem:** Google rejects apps for unused risky permissions (`SEND_SMS`, Location) or old `targetSdk`.<br>**Fix:** Remove unnecessary permissions & stay updated. |
| **4. Distribution** | Beta tracks & Staged Rollout | **Problem:** App works on Pixel but crashes on Xiaomi/Samsung battery savers.<br>**Fix:** Test Beta first & use **Staged Rollout** so you can pause immediately! |

---

### 4. Step-by-Step Worked Example (`app/build.gradle`)
```groovy
android {
    namespace "com.example.studynotes"
    compileSdk 35

    defaultConfig {
        applicationId "com.example.studynotes"
        minSdk 24
        targetSdk 35
        versionCode 4         // Increase +1 for every Play Store upload
        versionName "1.3.0"   // Shown to users
    }

    signingConfigs {
        release {
            storeFile file("../upload-keystore.jks")
            storePassword System.getenv("KEYSTORE_PWD")
            keyAlias "upload_key"
            keyPassword System.getenv("KEY_PWD")
        }
    }

    buildTypes {
        release {
            minifyEnabled true       // Runs R8 shrinking & obfuscation
            shrinkResources true     // Removes unused images/XML
            proguardFiles getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro"
            signingConfig signingConfigs.release
        }
    }
}
```
Create the Play-ready `.aab` file via:
```bash
./gradlew bundleRelease
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** `.aab` cuts user download sizes by 15–35%, Play App Signing prevents lost-key disasters, and Staged Rollouts prevent global crashes.
- **Disadvantages:** Strict Play Store review waits (days) and mandatory 12-tester closed-testing rules for brand-new personal accounts.
- **Applications:** Public Play Store apps, Enterprise company internal apps, Samsung Galaxy Store apps.

---

### 6. Exam Memory Hook
- **4 Stages:** **1. Build (`.aab` + R8)** -> **2. Sign (`.jks` Keystore + Play App Signing)** -> **3. Publish (Console + Review)** -> **4. Distribute (Beta + Staged Rollout)**.
- **Version Numbers:** `versionCode` = integer for Play Store (`1, 2, 3`); `versionName` = display text (`"1.3.0"`).
- **4 Challenges:** R8 deleting needed code, Lost Keystore, Play Policy rejection, Brand/Device crashes.""",
        "examTip": "Mention **Android App Bundle (`.aab`)**, **Keystore + Play App Signing**, **Testing Tracks (Internal/Beta/Staged)**, and **1 challenge per stage**.",
    },
    {
        "id": "mad-11",
        "unitNumber": 1,
        "topics": ["AndroidManifest.xml & Components"],
        "coreRelevance": 11,
        "primaryQuestion": "What is AndroidManifest.xml? Explain its structure and all key components declared in it.",
        "sources": [
            ("Winter 2025", "Q.2 OR (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**`AndroidManifest.xml`** is the mandatory master setup file at the root of every Android app (`app/src/main/AndroidManifest.xml`). Think of it as the **app's official ID card and rulebook** for the Android OS and Google Play Store—telling Android what permissions the app needs, what hardware it uses, its icon/name, and listing every `Activity`, `Service`, `BroadcastReceiver`, and `ContentProvider`.

---

### 2. Detailed Explanation

#### Main Parts of `AndroidManifest.xml`
1. **Root `<manifest>` Tag:**
   - Top outer tag holding the `xmlns:android` namespace and app identity.
2. **`<uses-permission>` & `<uses-feature>` Tags (Outside `<application>`):**
   - `<uses-permission>`: Asks permission for protected features like `INTERNET`, `CAMERA`, or `POST_NOTIFICATIONS`.
   - `<uses-feature>`: Tells Google Play which hardware the app needs (put `required="false"` if camera/GPS is optional so tablets can still install!).
3. **`<application>` Wrapper Tag:**
   - Sets app-wide look and behavior: `android:icon` (launcher icon), `android:label` (app name), `android:theme`, and `android:allowBackup`.
4. **The 4 Core Components Declared Inside `<application>`:**
   - **`<activity>`:** Lists every UI screen. The first launch screen contains an **`<intent-filter>`** with **`MAIN`** + **`LAUNCHER`** so its icon shows in the phone's app menu! (Android 12+ requires `android:exported="true"` or `"false"` whenever `<intent-filter>` is present.)
   - **`<service>`:** Registers background/music/sync services.
   - **`<receiver>`:** Registers static `BroadcastReceiver` listeners (like `BOOT_COMPLETED`).
   - **`<provider>`:** Registers `ContentProvider` or `FileProvider` data-sharing components (`android:authorities`).

---

### 3. Visual Tree Hierarchy & Component Table

```text
<manifest>
  |-- <uses-permission android:name="..." />
  |-- <uses-feature android:name="..." android:required="false" />
  '-- <application android:icon="..." android:label="..." android:theme="...">
        |-- <activity android:name=".MainActivity" android:exported="true">
        |     '-- <intent-filter> (ACTION MAIN + CATEGORY LAUNCHER)
        |-- <service android:name=".MusicService" android:exported="false" />
        |-- <receiver android:name=".BootReceiver" android:exported="true" />
        '-- <provider android:name="androidx.core.content.FileProvider"
                      android:authorities="com.example.app.provider" />
```

| XML Tag | Component Registered | Important Attributes |
|---|---|---|
| `<activity>` | UI Screen | `android:name`, `android:exported`, `<intent-filter>` |
| `<service>` | Background Worker | `android:name`, `android:exported`, `android:foregroundServiceType` |
| `<receiver>` | Broadcast Listener | `android:name`, `android:exported`, `android:enabled` |
| `<provider>` | Shared Data Provider | `android:name`, `android:authorities`, `android:exported` |
| `<uses-permission>` | Security Access | `android:name="android.permission.CAMERA"` |

---

### 4. Step-by-Step Worked Example (Complete `AndroidManifest.xml`)

```xml
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <!-- 1. Permissions & Hardware Outside <application> -->
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-feature android:name="android.hardware.camera" android:required="false" />

    <!-- 2. Global App Settings -->
    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:theme="@style/Theme.Material3.DayNight">

        <!-- 3. Entry Launch Screen -->
        <activity
            android:name=".MainActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

        <activity android:name=".ProfileActivity" android:exported="false" />

        <!-- 4. Background Music Service -->
        <service android:name=".AudioPlaybackService" android:exported="false" />

        <!-- 5. Broadcast Receiver -->
        <receiver android:name=".ReminderBootReceiver" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.BOOT_COMPLETED" />
            </intent-filter>
        </receiver>

        <!-- 6. ContentProvider (FileProvider) -->
        <provider
            android:name="androidx.core.content.FileProvider"
            android:authorities="com.example.studynotes.fileprovider"
            android:exported="false"
            android:grantUriPermissions="true">
            <meta-data
                android:name="android.support.FILE_PROVIDER_PATHS"
                android:resource="@xml/file_paths" />
        </provider>

    </application>
</manifest>
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Lets Android and Play Store see every permission and entry screen from one clean file before running code, and filters out incompatible phones automatically.
- **Disadvantages:** Forgetting to declare an Activity crashes the app immediately (`ActivityNotFoundException`); forgetting `android:exported` on Android 12+ stops the app from compiling.
- **Applications:** Every Android app needs `AndroidManifest.xml` for permissions, app icons, deep links, and AdMob/Firebase config.

---

### 6. Exam Memory Hook
- **4 Components Inside `<application>`:** `<activity>`, `<service>`, `<receiver>`, `<provider>`.
- **Permissions Sit Outside `<application>`:** directly under `<manifest>`.
- **App Drawer Pair:** `action.MAIN` + `category.LAUNCHER` makes the app icon show up!
- **`android:exported` Rule:** Required on any component using `<intent-filter>` on Android 12+.""",
        "examTip": "Show `<application>` wrapping all 4 components (`<activity>`, `<service>`, `<receiver>`, `<provider>`) plus `<uses-permission>` and the `MAIN`/`LAUNCHER` filter.",
    },
    {
        "id": "mad-12",
        "unitNumber": 2,
        "topics": ["Views, Widgets & XML Form Design"],
        "coreRelevance": 10,
        "primaryQuestion": "What is a View in Android? Explain any three commonly used Views with their unique properties and XML examples.",
        "sources": [
            ("Summer 2026", "Q.2 (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
A **View** (`android.view.View`) is the basic visible building block of every Android screen—anything you can see or tap on a screen (like labels, text boxes, buttons, pictures, and checkboxes) is a `View`. Every `View` takes up a neat rectangular area, draws itself on screen, and listens for user taps or typing, while **`ViewGroup`** (Layouts) holds and arranges multiple `View`s together.

---

### 2. Detailed Explanation

#### Universal Properties Shared by All Views
Every View requires `android:layout_width` and `android:layout_height` (`"match_parent"`, `"wrap_content"`, or exact `dp`), along with `android:id` (unique name), `android:padding` (inner gap), `android:layout_margin` (outer gap), and `android:visibility`.

#### 3 Most Commonly Used Android Views in Detail

1. **`TextView` (Read-Only Text Label):**
   - **Job:** Shows headings, labels, prices, or instructions on screen.
   - **Unique Properties:**
     - `android:text`: The string to display (`"Welcome"` or `@string/title`).
     - `android:textSize`: Text size always written in **`sp`** (`18sp`) so users with large phone fonts can read easily.
     - `android:textColor` & `android:textStyle`: Hex color (`#0F172A`) and font style (`bold`, `italic`).
     - `android:maxLines` & `android:ellipsize="end"`: Cuts off overly long lines neatly with `...`.

2. **`EditText` (Typing Input Box):**
   - **Job:** Inherits from `TextView`, letting users type names, emails, passwords, and phone numbers.
   - **Unique Properties:**
     - `android:hint`: Light gray helper text that disappears as soon as the user starts typing.
     - `android:inputType`: Picks the right phone keyboard automatically (`textEmailAddress` shows `@`, `phone` shows numbers, `textPassword` hides letters with dots).
     - `android:maxLength` & `android:imeOptions`: Limits character count and sets keyboard corner button (`actionSearch`, `actionDone`).

3. **`Button` (Clickable Action Button):**
   - **Job:** A clickable push button triggering actions like *Save*, *Login*, or *Pay*.
   - **Unique Properties:**
     - `android:backgroundTint`: Colors the Material button cleanly without losing its rounded shape or ripple click effect.
     - `android:enabled`: `"true"` or `"false"` to gray out submits until inputs look valid.
     - `android:drawableStart`: Places a small icon cleanly beside the button text.

---

### 3. Visual Class Tree & Quick Reference Table

```text
                  java.lang.Object
                         |
                         v
                 android.view.View
          +--------------+--------------+
          |                             |
          v                             v
    Widget Subclasses           android.view.ViewGroup
    |-- ImageView               |-- LinearLayout
    |-- ProgressBar             |-- RelativeLayout
    '-- TextView                '-- ConstraintLayout
          |-- Button
          |-- EditText
          '-- CheckBox / Switch
```

| View Widget | Parent | 4 Key XML Attributes | Common Java Call |
|---|---|---|---|
| **`TextView`** | `View` | `text`, `textSize` (`sp`), `textStyle`, `ellipsize` | `tv.setText("Hi")` |
| **`EditText`** | `TextView` | `hint`, `inputType`, `maxLength`, `imeOptions` | `et.getText().toString()` |
| **`Button`** | `TextView` | `text`, `backgroundTint`, `enabled`, `drawableStart` | `btn.setOnClickListener(...)` |

---

### 4. Step-by-Step Worked Example (Greeter Screen XML + Java)

```xml
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="20dp">

    <TextView
        android:id="@+id/tvGreeting"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="Welcome Student"
        android:textColor="#0F172A"
        android:textSize="22sp"
        android:textStyle="bold" />

    <EditText
        android:id="@+id/etStudentName"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="16dp"
        android:hint="Enter your name"
        android:inputType="textPersonName"
        android:maxLength="40" />

    <Button
        android:id="@+id/btnGreet"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="16dp"
        android:backgroundTint="#059669"
        android:text="Say Hello" />
</LinearLayout>
```
```java
TextView tvGreeting = findViewById(R.id.tvGreeting);
EditText etStudentName = findViewById(R.id.etStudentName);
Button btnGreet = findViewById(R.id.btnGreet);

btnGreet.setOnClickListener(v -> {
    String name = etStudentName.getText().toString().trim();
    if (!name.isEmpty()) {
        tvGreeting.setText("Hello, " + name + "!");
    } else {
        etStudentName.setError("Please enter your name");
    }
});
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Ready-made accessibility support, automatic text preservation on screen rotation (when `android:id` is set), and fast drag-and-drop UI design.
- **Disadvantages:** Creating hundreds of Views manually for long lists lags—use **`RecyclerView`** for long scrollable lists instead.
- **Applications:** Login screens, search headers, calculators, registration forms.

---

### 6. Exam Memory Hook
- **`View` vs `ViewGroup`:** **`View`** = visible widget (`Button`, `TextView`); **`ViewGroup`** = invisible layout box (`LinearLayout`).
- **Units Rule:** **`sp`** for text (`textSize`), **`dp`** for padding, margins, and sizes!
- **Inheritance:** Both **`EditText`** and **`Button`** extend **`TextView`**!""",
        "examTip": "Use **`sp` for `textSize`** and **`dp` for margins/sizes**, highlight `android:inputType` on `EditText`, and show clean XML + Java code.",
    },
    {
        "id": "mad-13",
        "unitNumber": 2,
        "topics": ["Views, Widgets & XML Form Design"],
        "coreRelevance": 10,
        "primaryQuestion": "Design a Profile Edit Form (profile picture, username, email, mobile number, bio): identify the Layout and Views used and write the XML layout code.",
        "sources": [
            ("Summer 2026", "Q.2 OR (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
To build a clean **Profile Edit Form** in Android, you combine a scrollable layout container with focused UI widgets (`ImageView`, `TextView`, `EditText`, `Button`) so users can easily update their photo, username, email, phone number, and multi-line bio on any phone—even when the on-screen keyboard pops up and covers half the display!

---

### 2. Detailed Explanation

#### Part (i): Identifying the Best Layout & Views
1. **Chosen Layout — `ScrollView` wrapping a vertical `LinearLayout`:**
   - **Why `ScrollView`?** When a user taps the *Phone* or *Bio* box, the keyboard slides up and covers 40% of small phone screens. Wrapping inside a **`ScrollView`** lets the user scroll smoothly to reach every input box and the *"Save Profile"* button!
   - **Why vertical `LinearLayout` inside?** Form inputs go neatly top-to-bottom in one clean column (`ScrollView` only holds 1 direct child!).
2. **Views Mapped to Each Form Field:**
   - **Profile Picture:** `ImageView` (`110dp x 110dp` photo preview) + `"Change Photo"` `Button`.
   - **Field Titles:** `TextView` labels (`"Username"`, `"Email Address"`, `"Mobile Number"`, `"Bio"`).
   - **Username:** `EditText` (`android:inputType="textPersonName"`).
   - **Email Address:** `EditText` (`android:inputType="textEmailAddress"` — puts `@` on the keyboard automatically!).
   - **Mobile Number:** `EditText` (`android:inputType="phone"`, `android:maxLength="15"` — opens numeric dial pad!).
   - **Bio Information:** `EditText` (`android:inputType="textMultiLine"`, `android:minLines="4"`, `android:gravity="top|start"` so typing starts at top-left).
   - **Submit Action:** `Button` (`"Save Profile"`).

#### Component Table
| Form Part | Android Component | Key XML Settings |
|---|---|---|
| Outer Scroll Wrapper | `ScrollView` + vertical `LinearLayout` | `fillViewport="true"`, `orientation="vertical"` |
| Profile Photo | `ImageView` + `Button` | `110dp x 110dp`, `scaleType="centerCrop"` |
| Username | `EditText` | `inputType="textPersonName"` |
| Email | `EditText` | `inputType="textEmailAddress"` |
| Mobile Number | `EditText` | `inputType="phone"`, `maxLength="15"` |
| Bio Box | `EditText` | `inputType="textMultiLine"`, `minLines="4"`, `gravity="top|start"` |

---

### 3. Visual Sketch of the Form

```text
+------------------------------------------+
|              Edit Profile                |
|              [ (Photo) ]                 | <-- ImageView
|             [Change Photo]               | <-- Button
|  Username:                               |
|  [ Aarav Patel                         ] | <-- EditText (textPersonName)
|  Email Address:                          |
|  [ aarav@example.com                   ] | <-- EditText (textEmailAddress)
|  Mobile Number:                          |
|  [ +91 9876543210                      ] | <-- EditText (phone)
|  Bio:                                    |
|  [ Android developer who loves clean UI ]| <-- EditText (textMultiLine,
|  [ and simple mobile apps.             ] |               minLines=4)
|  [            SAVE PROFILE             ] | <-- Button
+------------------------------------------+
   (Inside ScrollView so keyboard never hides fields!)
```

---

### 4. Step-by-Step Worked Example (Part ii: Complete `activity_edit_profile.xml`)

```xml
<?xml version="1.0" encoding="utf-8"?>
<ScrollView xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:fillViewport="true">

    <LinearLayout
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:orientation="vertical"
        android:padding="20dp">

        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_gravity="center_horizontal"
            android:text="Edit Profile"
            android:textSize="22sp"
            android:textStyle="bold" />

        <!-- Profile Picture -->
        <ImageView
            android:id="@+id/ivProfilePic"
            android:layout_width="110dp"
            android:layout_height="110dp"
            android:layout_gravity="center_horizontal"
            android:layout_marginTop="16dp"
            android:contentDescription="User Profile Photo"
            android:scaleType="centerCrop"
            android:src="@mipmap/ic_launcher_round" />

        <Button
            android:id="@+id/btnChangePhoto"
            style="?android:attr/borderlessButtonStyle"
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_gravity="center_horizontal"
            android:text="Change Photo" />

        <!-- Username -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="12dp"
            android:text="Username"
            android:textStyle="bold" />

        <EditText
            android:id="@+id/etUsername"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:hint="Enter username"
            android:inputType="textPersonName" />

        <!-- Email -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="12dp"
            android:text="Email Address"
            android:textStyle="bold" />

        <EditText
            android:id="@+id/etEmail"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:hint="name@example.com"
            android:inputType="textEmailAddress" />

        <!-- Mobile Number -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="12dp"
            android:text="Mobile Number"
            android:textStyle="bold" />

        <EditText
            android:id="@+id/etMobile"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:hint="+91 9876543210"
            android:inputType="phone"
            android:maxLength="15" />

        <!-- Bio -->
        <TextView
            android:layout_width="wrap_content"
            android:layout_height="wrap_content"
            android:layout_marginTop="12dp"
            android:text="Bio"
            android:textStyle="bold" />

        <EditText
            android:id="@+id/etBio"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:gravity="top|start"
            android:hint="Tell something about yourself..."
            android:inputType="textMultiLine|textCapSentences"
            android:maxLength="200"
            android:minLines="4" />

        <!-- Save Button -->
        <Button
            android:id="@+id/btnSaveProfile"
            android:layout_width="match_parent"
            android:layout_height="wrap_content"
            android:layout_marginTop="24dp"
            android:backgroundTint="#059669"
            android:text="Save Profile" />

    </LinearLayout>
</ScrollView>
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Keyboard never hides lower fields (`ScrollView`), smart keyboard layouts automatically match email/phone inputs, and clean spacing feels pleasant on small phones.
- **Disadvantages:** `ScrollView` allows **only one direct child** (`LinearLayout`), so placing two views directly inside `ScrollView` causes a crash.
- **Applications:** Profile editors, registration/KYC forms, shipping checkout pages.

---

### 6. Exam Memory Hook
- **Container Pair:** **`ScrollView` -> 1 vertical `LinearLayout`**.
- **4 Smart `inputType` Values:**
  - Username -> `textPersonName`
  - Email -> `textEmailAddress`
  - Phone -> `phone`
  - Bio -> `textMultiLine` + `minLines="4"` + `gravity="top|start"`
- **Units:** `dp` for image/padding, `sp` for text sizes!""",
        "examTip": "Identify **`ScrollView` + vertical `LinearLayout`** clearly and set specific **`android:inputType`** values (`textEmailAddress`, `phone`, `textMultiLine`) for full marks.",
    },
    {
        "id": "mad-14",
        "unitNumber": 3,
        "topics": ["Content Providers"],
        "coreRelevance": 10,
        "primaryQuestion": "What is a Content Provider in Android? List built-in content providers and explain any one in detail with an example.",
        "sources": [
            ("Winter 2025", "Q.3 OR (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
A **Content Provider** (`android.content.ContentProvider`) is one of Android's 4 core components that manages a structured set of data and lets **other apps safely read or edit allowed parts of that data**. Normally, Android locks every app inside its own private space so WhatsApp cannot sneak into your Contacts app's private SQLite file directly—instead, WhatsApp asks Android's **`ContentResolver`** using a standard **`Content URI`** address!

---

### 2. Detailed Explanation

#### How Content Providers Work (4 Key Terms)
1. **`ContentProvider` (Data Owner):** Wraps data (SQLite DB or files) and gives 6 standard methods: `query()`, `insert()`, `update()`, `delete()`, `getType()`, and `onCreate()`.
2. **`ContentResolver` (Client Helper):** Other apps call `getContentResolver()` to request data cleanly without touching raw database files.
3. **Content URI (`content://authority/path/id`):** The web-like address naming which provider and table you want:
   - `content://` -> Fixed prefix.
   - `authority` -> Unique provider name (e.g., `com.android.contacts`).
   - `path` -> Specific table (e.g., `phones`).
4. **Permissions Protection:** Calling apps must hold manifest/runtime permissions like `READ_CONTACTS` before Android lets `ContentResolver` pass queries through!

#### Built-in Native Android Content Providers
| Built-in Provider | What Data It Shares | Permission Required |
|---|---|---|
| **`ContactsContract`** | Phone contacts, names, numbers, emails | `READ_CONTACTS` / `WRITE_CONTACTS` |
| **`MediaStore`** | Photos, songs, videos, downloads on phone | `READ_MEDIA_IMAGES` / `AUDIO` / `VIDEO` |
| **`CalendarContract`** | User calendar events & reminders | `READ_CALENDAR` / `WRITE_CALENDAR` |
| **`CallLog`** | Recent incoming/outgoing/missed calls | `READ_CALL_LOG` |
| **`UserDictionary`** | Saved custom keyboard words | `READ_USER_DICTIONARY` |
| **`Settings.System`** | Brightness, ringtone, screen timeout | `WRITE_SETTINGS` |

#### Detailed Look at `ContactsContract`
- `ContactsContract` stores your device address book cleanly and lets approved apps (WhatsApp, Truecaller) query `ContactsContract.CommonDataKinds.Phone.CONTENT_URI` via `getContentResolver().query()`, receiving back a standard `Cursor` holding display names and phone numbers!

---

### 3. Visual Cross-App Flow Diagram

```text
+-------------------------+      1. query(CONTENT_URI)     +-------------------------+
| Your App (needs Contact)| -----------------------------> | ContentResolver         |
| [Has READ_CONTACTS]     |                                | (Android Bridge)        |
+-------------------------+                                +------------+------------+
            ^                                                           |
            | 4. Returns Cursor                             2. Checks   | permission &
            |    (Names + Numbers)                          authority   | passes request
            |                                                           v
+-----------+-------------+      3. Queries Contacts DB    +------------+------------+
| Contacts SQLite DB      | <----------------------------- | ContactsContentProvider |
+-------------------------+                                +-------------------------+
```

---

### 4. Step-by-Step Worked Example (`ContactsContract`)

**Step 1:** Declare permission in `AndroidManifest.xml`:
```xml
<uses-permission android:name="android.permission.READ_CONTACTS" />
```

**Step 2:** Ask permission and read contact names + phone numbers via `ContentResolver`:
```java
package com.example.contactsdemo;

import android.Manifest;
import android.content.ContentResolver;
import android.content.pm.PackageManager;
import android.database.Cursor;
import android.net.Uri;
import android.os.Bundle;
import android.provider.ContactsContract;
import android.util.Log;
import androidx.appcompat.app.AppCompatActivity;
import androidx.core.app.ActivityCompat;
import androidx.core.content.ContextCompat;
import java.util.ArrayList;
import java.util.List;

public class ContactsActivity extends AppCompatActivity {

    private static final int REQ_CONTACTS = 201;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_contacts);

        if (ContextCompat.checkSelfPermission(this, Manifest.permission.READ_CONTACTS)
                == PackageManager.PERMISSION_GRANTED) {
            List<String> contacts = fetchPhoneContacts();
            Log.d("ContactsDemo", "Loaded count: " + contacts.size());
        } else {
            ActivityCompat.requestPermissions(
                    this, new String[]{Manifest.permission.READ_CONTACTS}, REQ_CONTACTS
            );
        }
    }

    public List<String> fetchPhoneContacts() {
        List<String> contactList = new ArrayList<>();
        ContentResolver resolver = getContentResolver();

        Uri phoneUri = ContactsContract.CommonDataKinds.Phone.CONTENT_URI;
        String[] columns = {
                ContactsContract.CommonDataKinds.Phone.DISPLAY_NAME,
                ContactsContract.CommonDataKinds.Phone.NUMBER
        };

        Cursor cursor = resolver.query(
                phoneUri, columns, null, null,
                ContactsContract.CommonDataKinds.Phone.DISPLAY_NAME + " ASC"
        );

        if (cursor != null) {
            int nameCol = cursor.getColumnIndexOrThrow(ContactsContract.CommonDataKinds.Phone.DISPLAY_NAME);
            int numCol = cursor.getColumnIndexOrThrow(ContactsContract.CommonDataKinds.Phone.NUMBER);

            while (cursor.moveToNext()) {
                contactList.add(cursor.getString(nameCol) + " : " + cursor.getString(numCol));
            }
            cursor.close();
        }
        return contactList;
    }
}
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Keeps app data secure behind explicit user permissions, hides database storage details behind clean URIs, and shares data smoothly across separate apps.
- **Disadvantages:** Writing your *own* custom `ContentProvider` requires extra URI matching setup code.
- **Applications:** WhatsApp syncing phone contacts, Instagram/Gallery reading `MediaStore` photos, sharing camera files via `FileProvider`.

---

### 6. Exam Memory Hook
- **3-Step Chain:** **Your App** -> **`ContentResolver`** -> **`content://authority/path`** -> **`ContentProvider`**.
- **6 Provider Methods:** `onCreate`, `query`, `insert`, `update`, `delete`, `getType`.
- **5 Built-in Providers:** `ContactsContract`, `MediaStore`, `CalendarContract`, `CallLog`, `UserDictionary`.""",
        "examTip": "Show **ContentResolver -> `content://...` URI -> ContentProvider**, list 4+ native providers (`ContactsContract`, `MediaStore`, `CalendarContract`, `CallLog`), and show a `query()` example.",
    },
    {
        "id": "mad-15",
        "unitNumber": 3,
        "topics": ["Services & Service Lifecycle"],
        "coreRelevance": 11,
        "primaryQuestion": "Write two differences between Activity and Service in Android, and explain the Service lifecycle in detail.",
        "sources": [
            ("Summer 2026", "Q.3 OR (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
A **Service** (`android.app.Service`) is an Android app component built to run **long background tasks with NO visible screen** (like playing Spotify music while you chat on WhatsApp, downloading large files, or tracking GPS steps). Even if you minimize the app, a Service keeps working smoothly in the background!

---

### 2. Detailed Explanation

#### Activity vs. Service Differences
| Difference Point | `Activity` | `Service` |
|---|---|---|
| **1. Has a Screen (UI)?** | **Yes** — draws XML screens for user taps | **No** — runs invisibly without any UI |
| **2. Main Job** | Shows screen & handles user clicks | Runs long background jobs (music, downloads, GPS) |
| **3. How Started** | `startActivity(intent)` | `startService()`, `startForegroundService()`, or `bindService()` |
| **4. When Minimized** | Pauses/stops (`onPause -> onStop`) | Keeps running smoothly in background! |

*(Important Trap: Both Activities and Services run on the app's **Main Thread** by default—so heavy downloads inside a Service must still use a background Thread/Coroutine so the app doesn't freeze!)*

#### 3 Types of Android Services
1. **Foreground Service:** Performs jobs the user clearly notices (music player, workout GPS) and must display a small ongoing status-bar notification (`startForeground()`).
2. **Background Service:** Invisible silent work (heavily restricted on Android 8+ to save battery—modern apps use **`WorkManager`** for scheduled jobs).
3. **Bound Service:** Lets an Activity connect (`bindService()`) and talk back-and-forth directly to the Service like a live client–server helper.

#### Service Lifecycle Methods (Two Paths)
1. **Started Service Path (`startService()`):**
   - **`onCreate()`:** Runs **only once** when Service is first created.
   - **`onStartCommand()`:** Runs **every time** `startService()` is called. Returns a restart rule:
     - `START_STICKY`: Recreate automatically if OS kills it for RAM (best for music players).
     - `START_NOT_STICKY`: Do not auto-restart if killed.
     - `START_REDELIVER_INTENT`: Restart and replay the exact last Intent (best for file downloads).
   - **`onDestroy()`:** Stops threads, closes audio players, and runs cleanup when `stopSelf()` or `stopService()` is called.
2. **Bound Service Path (`bindService()`):**
   - `onCreate()` -> **`onBind()`** (returns `IBinder` link) -> Clients talk -> **`onUnbind()`** (when all clients disconnect) -> optional `onRebind()` -> `onDestroy()`.

---

### 3. Visual Side-by-Side Service Lifecycle Diagram

```text
       STARTED SERVICE PATH                    BOUND SERVICE PATH
        startService()                           bindService()
               |                                       |
               v                                       v
       +---------------+                       +---------------+
       |  onCreate()   |                       |  onCreate()   |
       +-------+-------+                       +-------+-------+
               |                                       |
               v                                       v
       +---------------+                       +---------------+
       |onStartCommand |                       |   onBind()    |
       +-------+-------+                       +-------+-------+
               |                                       |
               v                                       v
     [ Service Running ]                     [ Clients Connected ]
               |                                       |
               | stopSelf() /                All clients call unbindService()
               | stopService()                         v
               v                               +---------------+
               |                               |  onUnbind()   |
               |                               +-------+-------+
               |                                       |
               +-------------------+-------------------+
                                   |
                                   v
                           +---------------+
                           |  onDestroy()  |
                           +-------+-------+
                                   |
                                   v
                         [ Service Stopped ]
```

---

### 4. Step-by-Step Worked Example (`MusicPlayerService.java`)

**Step 1:** Register Service inside `AndroidManifest.xml`:
```xml
<service android:name=".MusicPlayerService" android:exported="false" />
```

**Step 2:** Create `MusicPlayerService.java`:
```java
public class MusicPlayerService extends Service {

    private MediaPlayer mediaPlayer;

    @Override
    public void onCreate() {
        super.onCreate();
        mediaPlayer = MediaPlayer.create(this, R.raw.background_track);
        mediaPlayer.setLooping(true);
    }

    @Override
    public int onStartCommand(Intent intent, int flags, int startId) {
        Toast.makeText(this, "Music Service Started", Toast.LENGTH_SHORT).show();
        if (mediaPlayer != null && !mediaPlayer.isPlaying()) {
            mediaPlayer.start();
        }
        return START_STICKY; // Auto-restart if killed for memory
    }

    @Override
    public IBinder onBind(Intent intent) {
        return null; // null because this is a Started Service
    }

    @Override
    public void onDestroy() {
        super.onDestroy();
        if (mediaPlayer != null) {
            mediaPlayer.stop();
            mediaPlayer.release();
        }
        Toast.makeText(this, "Music Service Stopped", Toast.LENGTH_SHORT).show();
    }
}
```

**Step 3:** Start/Stop from `MainActivity`:
```java
startService(new Intent(this, MusicPlayerService.class)); // Runs onCreate + onStartCommand
stopService(new Intent(this, MusicPlayerService.class));  // Runs onDestroy
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Keeps music playing or files downloading smoothly even after switching to another app.
- **Disadvantages:** Runs on the Main UI Thread by default (heavy loops freeze UI unless run in a worker thread!); Android 8+ limits silent background services to save battery (use **`WorkManager`** instead).
- **Applications:** Spotify music player, Google Maps live GPS, WhatsApp background file sync.

---

### 6. Exam Memory Hook
- **2 Quick Differences:** Activity **has UI** / Service **has NO UI**; Activity pauses when minimized / Service **runs in background**.
- **2 Lifecycle Paths:** **Started** (`onCreate -> onStartCommand -> onDestroy`) vs **Bound** (`onCreate -> onBind -> onUnbind -> onDestroy`).
- **3 `onStartCommand` Flags:** `START_STICKY`, `START_NOT_STICKY`, `START_REDELIVER_INTENT`.
- **Golden Exam Tip:** Always state **"Services run on the Main Thread by default!"**""",
        "examTip": "Draw BOTH lifecycle branches side-by-side (**Started: `onStartCommand`** vs **Bound: `onBind`/`onUnbind`**) and state that Services use the main thread unless threaded.",
    },
    {
        "id": "mad-16",
        "unitNumber": 4,
        "topics": ["Frame-by-Frame & Tween Animations"],
        "coreRelevance": 9,
        "primaryQuestion": "What is Frame-by-Frame Animation? Explain creating frame-by-frame animation in Android with a suitable example.",
        "sources": [
            ("Winter 2025", "Q.3 (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Frame-by-Frame Animation** (also called **Drawable Animation**) creates movement by showing a fast series of separate pictures one after another inside an `ImageView`—just like flipping through a cartoon **flipbook** or playing a `.gif`! In Android, you list those images and timings inside an XML **`<animation-list>`** file and play them with the **`AnimationDrawable`** Java class.

---

### 2. Detailed Explanation

#### 4 Simple Pieces Needed
1. **Individual Frame Images (`res/drawable/`):** Place your step-by-step PNG or Vector images inside `res/drawable/` (for instance, `signal_red`, `signal_yellow`, `signal_green`).
2. **XML List File (`<animation-list>` inside `res/drawable/`):**
   - Root tag: `<animation-list android:oneshot="false">`.
   - `android:oneshot="false"` repeats the animation forever in a loop (`"true"` stops on the last picture).
   - Each frame uses an `<item android:drawable="@drawable/..." android:duration="1000" />` tag (`duration` is in milliseconds: `1000` = 1 second).
3. **`AnimationDrawable` Class:**
   - Attach the XML list as the `ImageView` background (`setBackgroundResource`), grab the `AnimationDrawable` object, and control it using **`start()`**, **`stop()`**, and **`isRunning()`**.
4. **Important Starting Rule:** **Never** call `anim.start()` inside `onCreate()` because the screen isn't ready yet! Always start it on a Button click or inside `onWindowFocusChanged(true)`.

---

### 3. Animation Type Comparison & Timeline Sketch

| Feature | Frame-by-Frame (`AnimationDrawable`) | Tween Animation (`res/anim/`) |
|---|---|---|
| **How It Animates** | Flips separate pre-drawn images fast | Stretches, fades, moves, or spins **1 image** |
| **Where XML Goes** | **`res/drawable/`** (`<animation-list>`) | **`res/anim/`** (`<alpha>`, `<scale>`, `<translate>`, `<rotate>`) |
| **Java Class Used** | `AnimationDrawable` | `Animation` + `AnimationUtils` |
| **Best Used For** | Walking game sprites, traffic lights, loading loops | Fading logos, button bounces, spinning refresh icons |

```text
[signal_red] --(1000ms)--> [signal_yellow] --(400ms)--> [signal_green] --(1000ms)--+
     ^                                                                             |
     +------------------ Repeats forever when android:oneshot="false" -------------+
```

---

### 4. Step-by-Step Worked Example (Animated Traffic Signal)

#### Step 1: Add Images & Create `res/drawable/traffic_animation.xml`
```xml
<?xml version="1.0" encoding="utf-8"?>
<animation-list xmlns:android="http://schemas.android.com/apk/res/android"
    android:oneshot="false">

    <item
        android:drawable="@drawable/signal_red"
        android:duration="1000" />
    <item
        android:drawable="@drawable/signal_yellow"
        android:duration="400" />
    <item
        android:drawable="@drawable/signal_green"
        android:duration="1000" />
</animation-list>
```

#### Step 2: Add an `ImageView` + Button in `activity_frame_anim.xml`
```xml
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:gravity="center"
    android:orientation="vertical"
    android:padding="20dp">

    <ImageView
        android:id="@+id/ivSignal"
        android:layout_width="180dp"
        android:layout_height="180dp"
        android:contentDescription="Animated Traffic Signal" />

    <Button
        android:id="@+id/btnToggleAnim"
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:layout_marginTop="20dp"
        android:text="Start / Stop Animation" />
</LinearLayout>
```

#### Step 3: Play & Stop Using `AnimationDrawable` in `FrameAnimActivity.java`
```java
public class FrameAnimActivity extends AppCompatActivity {

    private AnimationDrawable signalAnim;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_frame_anim);

        ImageView ivSignal = findViewById(R.id.ivSignal);
        Button btnToggleAnim = findViewById(R.id.btnToggleAnim);

        ivSignal.setBackgroundResource(R.drawable.traffic_animation);
        signalAnim = (AnimationDrawable) ivSignal.getBackground();

        btnToggleAnim.setOnClickListener(v -> {
            if (signalAnim.isRunning()) {
                signalAnim.stop();
            } else {
                signalAnim.start();
            }
        });
    }

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus && signalAnim != null) {
            signalAnim.start(); // Safe auto-start (never start inside onCreate!)
        }
    }
}
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Super simple to use when designers draw sprite sheets—zero math code needed!
- **Disadvantages:** Using dozens of big PNG pictures uses lots of RAM (can crash with `OutOfMemoryError`) and increases APK download size.
- **Applications:** 2D game character animations, loading spinners, animated tutorial icons.

---

### 6. Exam Memory Hook
- **Folder Trap:** Put `<animation-list>` inside **`res/drawable/`**, NOT `res/anim/`!
- **Must-Know Names:** `<animation-list android:oneshot="false">` + `<item android:duration="..."/>` + **`AnimationDrawable`**.
- **Rule:** Never call `anim.start()` in `onCreate()`—start it on button click or inside `onWindowFocusChanged(true)`!""",
        "examTip": "Memorize **`<animation-list>`** (`android:oneshot`, `android:duration`) inside `res/drawable/` and Java class **`AnimationDrawable`**.",
    },
    {
        "id": "mad-17",
        "unitNumber": 4,
        "topics": ["Frame-by-Frame & Tween Animations"],
        "coreRelevance": 9,
        "primaryQuestion": "What are the different Tween Animations in Android? Explain any one with an example.",
        "sources": [
            ("Winter 2025", "Q.4 OR (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Tween Animation** (short for *"in-betweening"*, also called **View Animation**) smoothly animates **one single View**—making it fade, grow, slide, or spin—by automatically calculating all middle frames between a start state and an end state! Tween XML files sit inside **`res/anim/`** and run cleanly using **`AnimationUtils.loadAnimation()`**.

---

### 2. Detailed Explanation

#### The 4 Types of Tween Animations in Android
1. **Alpha (`<alpha>` — Fade In / Fade Out):**
   - Changes how see-through (transparent) a view is, from `0.0` (invisible) to `1.0` (solid).
   - *Key Settings:* `fromAlpha`, `toAlpha`, `duration`.
2. **Scale (`<scale>` — Grow / Shrink):**
   - Resizes width and height larger or smaller around a center pivot point (`pivotX="50%"`, `pivotY="50%"`).
   - *Key Settings:* `fromXScale`, `toXScale`, `fromYScale`, `toYScale`, `pivotX`, `pivotY`.
3. **Translate (`<translate>` — Slide / Move):**
   - Slides a widget up, down, left, or right across the screen (`fromXDelta` to `toXDelta`).
   - *Key Settings:* `fromXDelta`, `toXDelta`, `fromYDelta`, `toYDelta`.
4. **Rotate (`<rotate>` — Spin Around):**
   - Turns a view clockwise or counter-clockwise by angles in degrees (`0` to `360`).
   - *Key Settings:* `fromDegrees`, `toDegrees`, `pivotX="50%"`, `pivotY="50%"`, `repeatCount`.

*(Bonus Tip: You can wrap 2+ animations inside a `<set>` tag to run them together, and control speed feel using an `interpolator` like `accelerate_decelerate_interpolator`!)*

---

### 3. Summary Table of All 4 Tween Types (`res/anim/`)

| Tween Type | XML Tag | Simple Effect | Main Attributes |
|---|---|---|---|
| **Alpha** | `<alpha>` | Fade in / fade out | `fromAlpha`, `toAlpha`, `duration` |
| **Scale** | `<scale>` | Shrink / zoom bigger | `fromXScale`, `toXScale`, `pivotX`, `pivotY` |
| **Translate** | `<translate>` | Slide left / right / up / down | `fromXDelta`, `toXDelta`, `fromYDelta`, `toYDelta` |
| **Rotate** | `<rotate>` | Spin in degrees | `fromDegrees`, `toDegrees`, `pivotX`, `pivotY` |
| **Combined** | `<set>` | Plays multiple effects together | `interpolator`, `startOffset` |

---

### 4. Step-by-Step Worked Example (**Rotate** Tween Animation)

Let us spin an app logo 360° smoothly twice around its exact center!

#### Step 1: Create `res/anim/rotate_spin.xml`
```xml
<?xml version="1.0" encoding="utf-8"?>
<set xmlns:android="http://schemas.android.com/apk/res/android"
    android:interpolator="@android:anim/accelerate_decelerate_interpolator">

    <rotate
        android:duration="1500"
        android:fromDegrees="0"
        android:toDegrees="360"
        android:pivotX="50%"
        android:pivotY="50%"
        android:repeatCount="2"
        android:repeatMode="restart" />

    <alpha
        android:duration="800"
        android:fromAlpha="0.2"
        android:toAlpha="1.0" />
</set>
```

#### Step 2: Load & Play in `TweenActivity.java`
```java
package com.example.tweendemo;

import android.os.Bundle;
import android.view.animation.Animation;
import android.view.animation.AnimationUtils;
import android.widget.Button;
import android.widget.ImageView;
import android.widget.Toast;
import androidx.appcompat.app.AppCompatActivity;

public class TweenActivity extends AppCompatActivity {

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_tween);

        ImageView ivLogo = findViewById(R.id.ivLogo);
        Button btnRotate = findViewById(R.id.btnRotate);

        // 1. Load XML animation from res/anim/
        Animation rotateAnim = AnimationUtils.loadAnimation(this, R.anim.rotate_spin);

        // 2. Optional listener to know when spin finishes
        rotateAnim.setAnimationListener(new Animation.AnimationListener() {
            @Override public void onAnimationStart(Animation animation) {}
            @Override public void onAnimationRepeat(Animation animation) {}
            @Override public void onAnimationEnd(Animation animation) {
                Toast.makeText(TweenActivity.this, "Spin Completed!", Toast.LENGTH_SHORT).show();
            }
        });

        // 3. Start animation on button click
        btnRotate.setOnClickListener(v -> ivLogo.startAnimation(rotateAnim));
    }
}
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Uses tiny memory (needs just 1 picture instead of 30 frames!), super easy XML setup, and keeps animations smooth.
- **Disadvantages:** Only moves the *picture* visually—if you slide a clickable Button with `<translate>`, its clickable area stays stuck at the old spot! (Use **Property Animation / `ObjectAnimator`** when moving clickable buttons.)
- **Applications:** Splash screen fade-ins (`Alpha`), refresh button spins (`Rotate`), heart-like pop animations (`Scale`), slide-in cards (`Translate`).

---

### 6. Exam Memory Hook
- **4 Tween Names — "A-S-T-R":** **A**lpha (Fade), **S**cale (Size), **T**ranslate (Move), **R**otate (Spin).
- **Folder:** Saved inside **`res/anim/`** (Frame animation goes in `res/drawable/`).
- **2-Line Trigger:** `Animation a = AnimationUtils.loadAnimation(this, R.anim.spin);` then `view.startAnimation(a);`.
- Always use **`pivotX="50%"` & `pivotY="50%"`** to spin/zoom from the exact middle!""",
        "examTip": "List all 4 tween types (**Alpha, Scale, Translate, Rotate**) stored in `res/anim/` and triggered with `AnimationUtils.loadAnimation()`.",
    },
    {
        "id": "mad-18",
        "unitNumber": 4,
        "topics": ["Notifications (NotificationChannel & Builder)"],
        "coreRelevance": 10,
        "primaryQuestion": "Give a real-world example of an Android Notification and explain the commonly used classes and methods involved in creating a notification.",
        "sources": [
            ("Summer 2026", "Q.4 (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
An **Android Notification** is a short alert message shown outside your app—in the phone's top **Status Bar**, **Notification Drawer**, **Lock Screen**, or as a floating **Banner**—to tell users about new messages, delivery updates, or reminders even when the app is closed. Since Android 8.0 (API 26), every alert must use a **`NotificationChannel`**, and Android 13 (API 33+) requires the `POST_NOTIFICATIONS` permission.

---

### 2. Detailed Explanation

#### Real-World Example: Food Delivery Update (Zomato / Swiggy)
When your food leaves the restaurant, the app pops up an alert reading:
- **Icon + Title:** *"Order #QB-408 Out for Delivery!"*
- **Body Text:** *"Your rider is 5 minutes away from your home."*
- **Tap Action:** Tapping the banner opens the live delivery map screen (`OrderTrackingActivity`) directly and removes the notification automatically (`setAutoCancel(true)`).

#### 4 Commonly Used Classes & Key Methods
1. **`NotificationChannel` (Mandatory on Android 8.0+ / API 26+):**
   - Groups alerts into user toggles (e.g., *"Order Updates"* vs *"Promo Offers"*) so users can mute ads without muting deliveries!
   - *Key Calls:* `new NotificationChannel(id, name, IMPORTANCE_HIGH)`, `setDescription(...)`, `manager.createNotificationChannel(channel)`.
2. **`NotificationCompat.Builder`:**
   - Builds the look and text of the alert cleanly across all Android versions:
     - `setSmallIcon(R.drawable.ic_notif)` *(Must be included or app crashes!)*
     - `setContentTitle("...")` & `setContentText("...")`
     - `setPriority(PRIORITY_HIGH)` *(Shows floating heads-up banner on older phones)*
     - `setContentIntent(pendingIntent)` *(Sets screen opened on tap)*
     - `setAutoCancel(true)` *(Deletes banner when user taps it)*
3. **`PendingIntent`:**
   - Wraps a normal `Intent` like a sealed permission ticket so Android's system bar can launch your screen later even if your app was closed.
   - *Call:* `PendingIntent.getActivity(ctx, 0, intent, FLAG_UPDATE_CURRENT | FLAG_IMMUTABLE)`.
4. **`NotificationManager` / `NotificationManagerCompat`:**
   - System tool that actually posts or clears alerts: `notify(id, builder.build())` and `cancel(id)`.

---

### 3. Visual Pipeline & Cheat Table

```text
[1. Make Channel (API 26+)] ---> [2. Wrap Screen Intent in PendingIntent]
                                          |
                                          v
[4. manager.notify(id, alert)] <--- [3. Build Look via NotificationCompat.Builder]
```

| Class | Key Methods | Simple Job |
|---|---|---|
| **`NotificationChannel`** | `setDescription()`, `enableVibration()` | Sets alert category & importance (API 26+) |
| **`NotificationCompat.Builder`** | `setSmallIcon()`, `setContentTitle()`, `setContentText()`, `setContentIntent()`, `setAutoCancel()` | Sets icon, title, text & click action |
| **`PendingIntent`** | `getActivity(..., FLAG_IMMUTABLE)` | Safe ticket allowing tap to open Activity |
| **`NotificationManager`** | `createNotificationChannel()`, `notify(id, n)`, `cancel(id)` | Shows or clears notification on screen |

---

### 4. Step-by-Step Worked Example (`OrderNotificationHelper.java`)

**Step 1:** Add permission in `AndroidManifest.xml` (for Android 13+):
```xml
<uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
```

**Step 2:** Create Channel & Show Food Order Alert:
```java
public class OrderNotificationHelper {

    public static final String CHANNEL_ID = "order_updates_channel";
    private static final int NOTIFICATION_ID = 1001;

    public static void showOrderOutForDelivery(Context context, String orderCode) {
        NotificationManager manager =
                (NotificationManager) context.getSystemService(Context.NOTIFICATION_SERVICE);

        // 1. Register NotificationChannel on Android 8.0+ (API 26+)
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            NotificationChannel channel = new NotificationChannel(
                    CHANNEL_ID,
                    "Order Tracking Updates",
                    NotificationManager.IMPORTANCE_HIGH
            );
            channel.setDescription("Live updates when your rider is near");
            manager.createNotificationChannel(channel);
        }

        // 2. Wrap target Activity inside PendingIntent
        Intent trackIntent = new Intent(context, OrderTrackingActivity.class);
        trackIntent.putExtra("order_id", orderCode);
        PendingIntent pendingIntent = PendingIntent.getActivity(
                context, 0, trackIntent,
                PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE
        );

        // 3. Build the Notification
        NotificationCompat.Builder builder = new NotificationCompat.Builder(context, CHANNEL_ID)
                .setSmallIcon(android.R.drawable.ic_dialog_info)
                .setContentTitle("Order " + orderCode + " Out for Delivery!")
                .setContentText("Your rider is 5 minutes away.")
                .setPriority(NotificationCompat.PRIORITY_HIGH)
                .setContentIntent(pendingIntent)
                .setAutoCancel(true);

        // 4. Display Notification
        manager.notify(NOTIFICATION_ID, builder.build());
    }
}
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Keeps users informed in real time without keeping the app open, and Channels let users block noisy promo alerts without muting important updates.
- **Disadvantages:** Sending too many spam notifications pushes users to block permissions or uninstall the app.
- **Applications:** Zomato/Amazon delivery updates, WhatsApp chat notifications, bank OTP/debit alerts, music player mini-controls.

---

### 6. Exam Memory Hook
- **4 Mandatory Classes:** `NotificationChannel` (API 26+) -> `PendingIntent` -> `NotificationCompat.Builder` -> `NotificationManager.notify()`.
- **Crash Warning:** Forgetting **`setSmallIcon()`** crashes immediately!
- **ID Match:** The `CHANNEL_ID` string in `NotificationChannel` and `Builder` must match!
- **Android 13+:** Always request **`POST_NOTIFICATIONS`** permission.""",
        "examTip": "Always mention **`NotificationChannel` (API 26+)**, **`NotificationCompat.Builder`**, **`PendingIntent`**, and **`NotificationManager.notify()`**.",
    },
    {
        "id": "mad-19",
        "unitNumber": 4,
        "topics": ["Screen Sizes, Densities & Drawables"],
        "coreRelevance": 9,
        "primaryQuestion": "Explain how designing layouts for different screen densities and sizes, together with advanced drawable resources, improves the user experience in Android.",
        "sources": [
            ("Summer 2026", "Q.4 (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
Android phones come in hundreds of different screen widths, tablet sizes, and pixel sharpness levels (`densities`). Building apps with **flexible units (`dp`, `sp`)**, size-specific layouts (`layout-sw600dp`), and **smart XML Drawable resources** (Vector icons, Nine-Patch `.9.png`, Shapes, and State Selectors) guarantees sharp icons, readable fonts, zero overlapping buttons, and a smooth **User Experience (UX)** on every phone or tablet!

---

### 2. Detailed Explanation

#### Part A: Designing for Different Screen Sizes & Pixel Densities
1. **Different Screen Layouts (`layout-sw600dp`, `layout-land`):**
   - Phones can show a 1-column list screen (`res/layout/`), while 7–10" tablets (`res/layout-sw600dp/`) show a **2-column split screen** (list on left + details on right), using wide space smartly instead of stretching ugly giant lines!
2. **Always Use `dp` and `sp` Instead of Raw `px`:**
   - Flagship phones squeeze 3x–4x more tiny pixels (`px`) per inch than budget phones. A `100px` button looks huge on an old cheap phone and tiny on a sharp 4K screen!
   - **`dp` (Density-independent Pixels)** keeps physical button sizes identical on all screens ($px = dp \times \frac{dpi}{160}$) so buttons stay easy to tap (~`48dp`).
   - **`sp` (Scale-independent Pixels)** is for font sizes so text grows nicely if visually impaired users raise their phone's System Font Size setting.
3. **Sharp Density Asset Folders:**
   - Supplying crisp icons inside `drawable-mdpi`, `hdpi`, `xhdpi`, `xxhdpi`, and `xxxhdpi` prevents blurry icons on high-res phones.

#### Part B: How Advanced Drawables Make UX Better
1. **Vector Drawables (`<vector>` XML):** Math-drawn XML icons (like SVG) that stay **100% razor sharp at any screen size**—one tiny XML file replaces 5 PNGs and keeps APK downloads small!
2. **Nine-Patch Images (`.9.png`):** Smart stretchable PNGs with 1px black guide marks telling Android *"stretch only the smooth middle, never blur the rounded corners!"* (used for chat bubbles!).
3. **Shape Drawables (`<shape>` XML):** Pure XML code to create rounded corners, colorful gradients, and borders cleanly without heavy background PNG images.
4. **State List Drawables (`<selector>` XML):** Automatically changes a button's color when tapped (`state_pressed="true"`) or disabled (`state_enabled="false"`), giving clear instant touch feedback.
5. **Layer List / Ripple Drawables:** Layers overlapping icons/shadows or Material ripple waves cleanly in XML.

---

### 3. Screen Density Reference Table & UX Flow

| Density Folder | Approximate DPI | Scale Factor (`px` per `1dp`) | Typical Phone |
|---|---|---|---|
| **`ldpi`** | ~120 dpi | `0.75x` | Very old mini screens |
| **`mdpi` (Base)** | ~160 dpi | **`1.0x`** (`1dp = 1px`) | Standard reference screen |
| **`hdpi`** | ~240 dpi | `1.5x` | Budget entry phones |
| **`xhdpi`** | ~320 dpi | `2.0x` | 720p HD phones |
| **`xxhdpi`** | ~480 dpi | `3.0x` | 1080p Full-HD phones |
| **`xxxhdpi`** | ~640 dpi | `4.0x` | Ultra-sharp QHD/4K flagships |

```text
dp & sp + Tablet Layouts (layout-sw600dp)  ---> Clean spacing, zero clipped text & comfy taps
       +
Vector + .9.png + <selector>/<shape>       ---> Razor-sharp icons + instant tap color feedback
       =
Smooth, Modern, Easy-to-Use Android App!
```

---

### 4. Step-by-Step Worked Example (`<selector>` + `<shape>` + Vector Drawable)

#### Example 1: Responsive Tactile Button (`res/drawable/btn_primary_selector.xml`)
Automatically changes color when tapped or disabled—using zero image files:
```xml
<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">

    <!-- Darker green when user holds down finger -->
    <item android:state_pressed="true">
        <shape android:shape="rectangle">
            <solid android:color="#047857" />
            <corners android:radius="12dp" />
        </shape>
    </item>

    <!-- Gray when button is disabled -->
    <item android:state_enabled="false">
        <shape android:shape="rectangle">
            <solid android:color="#94A3B8" />
            <corners android:radius="12dp" />
        </shape>
    </item>

    <!-- Normal bright green gradient -->
    <item>
        <shape android:shape="rectangle">
            <gradient
                android:angle="0"
                android:endColor="#059669"
                android:startColor="#10B981" />
            <corners android:radius="12dp" />
        </shape>
    </item>
</selector>
```

#### Example 2: Razor-Sharp Checkmark (`res/drawable/ic_check_vector.xml`)
```xml
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="24dp"
    android:height="24dp"
    android:viewportWidth="24"
    android:viewportHeight="24">
    <path
        android:fillColor="#059669"
        android:pathData="M9,16.17L4.83,12l-1.42,1.41L9,19 21,7l-1.41,-1.41z" />
</vector>
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** No blurry icons on flagship screens, smaller APK file sizes (`<vector>`), comfortable touch targets (`48dp`), and responsive layouts across phones & tablets.
- **Disadvantages:** Designing separate tablet folders (`layout-sw600dp`) and custom `.9.png` borders takes extra UI testing time.
- **Applications:** WhatsApp chat bubbles (`.9.png`), Tablet 2-pane news/email readers (`sw600dp`), sharp Material buttons (`<selector>` + `<shape>`).

---

### 6. Exam Memory Hook
- **Formula:** $px = dp \times \frac{dpi}{160}$ (`mdpi` = `160 dpi` = 1:1).
- **`dp` vs `sp`:** **`dp`** = margins, buttons (`48dp`); **`sp`** = text sizes (`textSize`).
- **4 Advanced Drawables:** **Vector (`<vector>`)**, **Nine-Patch (`.9.png`)**, **Shape (`<shape>`)**, **State List (`<selector>`)**.
- **Tablet Folder:** `res/layout-sw600dp/`.""",
        "examTip": "Include **`dp` vs `sp`**, **size/density folders (`layout-sw600dp`, `drawable-xxhdpi`)**, **Vector Drawables**, and **Nine-Patch + `<selector>` state lists**.",
    },
    {
        "id": "mad-20",
        "unitNumber": 5,
        "topics": ["Camera API & Image Capture"],
        "coreRelevance": 10,
        "primaryQuestion": "Explain how to use the Camera API / Camera Intent to capture an image in an Android application with an example.",
        "sources": [
            ("Winter 2025", "Q.5 OR (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
There are two simple ways to let users snap photos in Android: (1) use an **Implicit Camera Intent (`MediaStore.ACTION_IMAGE_CAPTURE`)** that borrows the phone's built-in Camera app cleanly (best for profile photos or receipt scans), OR (2) build your own custom in-app viewfinder screen with Jetpack **`CameraX`** or **`Camera2`** APIs (best for live filters or QR scanners).

---

### 2. Detailed Explanation

#### Way 1: Built-in Camera Intent (`MediaStore.ACTION_IMAGE_CAPTURE`) — Easiest & Most Reliable
- **How It Works:** Instead of writing hundreds of lines for flash, autofocus, and sensor rotation yourself, your app opens the phone's built-in Camera app using **`ActivityResultLauncher`** (the modern replacement for old `startActivityForResult()`), and receives the captured photo right back!
- **Quick Thumbnail vs. Full-Size HD Photo:**
  - **`TakePicturePreview`:** Gives back a quick small `Bitmap` preview immediately—needs zero extra storage files or `FileProvider`!
  - **`TakePicture` + `FileProvider`:** Saves a big crisp **full-resolution photo** into an app file URI shared safely via `FileProvider` (Android 7+ blocks raw `file://` links).

#### Way 2: Direct Custom Camera APIs (`CameraX` & `Camera2`)
- **`Camera2` (`android.hardware.camera2`):** Low-level controls for pro camera apps needing manual ISO, shutter speed, and RAW photos.
- **Jetpack `CameraX`:** Easier modern wrapper around `Camera2` giving live camera previews (`Preview`), photo saving (`ImageCapture`), and QR/AI frame analysis (`ImageAnalysis`) without device-specific bugs.

---

### 3. Comparison Table & Camera Intent Steps

| Option | Best Used For | Permissions Needed | Difficulty |
|---|---|---|---|
| **Camera Intent (`ACTION_IMAGE_CAPTURE`)** | Profile pics, ID scans, quick snaps | Usually none (uses system Camera app) | **Very Easy** (~20 lines) |
| **Jetpack `CameraX`** | Custom filters, in-app QR scanner | `CAMERA` runtime permission | Medium |
| **`Camera2` API** | Pro manual DSLR apps | `CAMERA` runtime permission | Hard |

```text
[1. Tap "Take Photo"] -> [2. Launch System Camera via ActivityResultLauncher]
                                       |
                                       v
[4. Show Bitmap in ImageView] <- [3. User Snaps & Confirms Checkmark]
```

---

### 4. Step-by-Step Worked Example (Camera Intent with `ActivityResultLauncher`)

#### Step 1: Declare Optional Camera Hardware in `AndroidManifest.xml`
```xml
<!-- required="false" lets tablets without a camera still install the app -->
<uses-feature android:name="android.hardware.camera" android:required="false" />
```

#### Step 2: Launch Camera & Show Captured Image in `CameraActivity.java`
```java
package com.example.camerademo;

import android.graphics.Bitmap;
import android.os.Bundle;
import android.widget.Button;
import android.widget.ImageView;
import android.widget.Toast;
import androidx.activity.result.ActivityResultLauncher;
import androidx.activity.result.contract.ActivityResultContracts;
import androidx.appcompat.app.AppCompatActivity;

public class CameraActivity extends AppCompatActivity {

    private ImageView ivCapturedPhoto;

    // 1. Register ActivityResultLauncher to receive captured photo cleanly
    private final ActivityResultLauncher<Void> cameraLauncher =
            registerForActivityResult(
                    new ActivityResultContracts.TakePicturePreview(),
                    bitmap -> {
                        if (bitmap != null) {
                            ivCapturedPhoto.setImageBitmap(bitmap);
                            Toast.makeText(this, "Photo captured!", Toast.LENGTH_SHORT).show();
                        } else {
                            Toast.makeText(this, "Capture cancelled", Toast.LENGTH_SHORT).show();
                        }
                    }
            );

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_camera);

        ivCapturedPhoto = findViewById(R.id.ivCapturedPhoto);
        Button btnCapture = findViewById(R.id.btnCapture);

        // 2. Open built-in Camera app on button tap
        btnCapture.setOnClickListener(v -> cameraLauncher.launch(null));
    }
}
```
*(Note: To save a **full-resolution** photo instead of a thumbnail, create a temp JPEG file, convert it via `FileProvider.getUriForFile(...)`, and pass that `Uri` into `ActivityResultContracts.TakePicture()`!)*

---

### 5. Advantages, Disadvantages & Applications
- **Advantages (Camera Intent):** Takes crisp HDR photos using the phone maker's own Camera app in just ~20 lines of code, and respects user privacy cleanly.
- **Disadvantages:** Opens a separate camera app briefly over your app, and does not allow custom buttons or filters on top of the live camera screen.
- **Applications:** Profile photo uploads, shopping bill/receipt uploaders, KYC selfie verification, QR/barcode scanners (`CameraX`).

---

### 6. Exam Memory Hook
- **Standard Action:** **`MediaStore.ACTION_IMAGE_CAPTURE`**.
- **Modern Result API:** Use **`registerForActivityResult(new ActivityResultContracts.TakePicturePreview(), ...)`** (replaces old `startActivityForResult`).
- **Full-Res Rule:** Use **`FileProvider`** (`content://` URI) whenever saving full-size photos to disk!
- **Custom Viewfinder:** Mention **`CameraX` / `Camera2`** for in-app live previews.""",
        "examTip": "Show `MediaStore.ACTION_IMAGE_CAPTURE` using **`ActivityResultLauncher`** (replacing old `startActivityForResult`), and mention **Camera2 / CameraX** for custom camera screens.",
    },
    {
        "id": "mad-21",
        "unitNumber": 5,
        "topics": ["Audio & Video Playback (MediaPlayer / VideoView)"],
        "coreRelevance": 10,
        "primaryQuestion": "Explain how to implement audio and video playback in Android using relevant classes and methods.",
        "sources": [
            ("Summer 2026", "Q.5 OR (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
Android gives apps built-in media classes (`android.media` and `android.widget`) to play songs, sound effects, and videos (MP3, AAC, OGG, MP4) saved inside `res/raw/`, phone storage, or online links. For **Audio**, we mainly use **`MediaPlayer`**; for **Video**, we put a **`VideoView`** on screen paired with a **`MediaController`** (play/pause bar)—or Jetpack **Media3 ExoPlayer** for big streaming apps like YouTube!

---

### 2. Detailed Explanation

#### Part A: Playing Audio Using `MediaPlayer`
`MediaPlayer` moves through clean states (`Idle -> Prepared -> Started -> Paused -> Released`):
- **Important Methods:**
  1. `MediaPlayer.create(context, R.raw.song)` — Opens and prepares a local audio file saved inside `res/raw/` in one line.
  2. `setDataSource(url)` + `prepareAsync()` — Loads an online MP3 URL without freezing the UI screen.
  3. `start()`, `pause()`, `stop()`, `seekTo(ms)`, `setLooping(true)` — Normal play, pause, jump, and repeat controls.
  4. **`release()`** — Always call inside `onStop()` when the user leaves so the phone's audio chip is freed cleanly!

#### Part B: Playing Video Using `VideoView` + `MediaController`
- **`VideoView`:** A simple UI box you drag into XML that plays video directly (`setVideoURI()`, `setVideoPath()`, `start()`, `pause()`, `stopPlayback()`).
- **`MediaController`:** Adds a ready-made floating **Play / Pause / Fast-Forward / Timeline Slider** bar onto `VideoView` automatically (`controller.setAnchorView(videoView)` and `videoView.setMediaController(controller)`).
- **Modern Streaming Alternative (`Media3 ExoPlayer`):** Used by Netflix/Spotify/YouTube for adaptive HD/4K streaming (HLS/DASH) and DRM protection.

---

### 3. Audio & Video API Comparison Table

| Tool | Best Used For | Has Built-In Play Bar? | Clean Up Call |
|---|---|---|---|
| **`MediaPlayer`** | Audio clips, podcasts, alarm sounds | No (add your own Play/Pause buttons) | **`mediaPlayer.release()`** |
| **`VideoView` + `MediaController`** | Playing local MP4 clips or basic videos | **Yes** (`MediaController` scrubber!) | `videoView.stopPlayback()` |
| **Jetpack `ExoPlayer`** | Big video streaming apps (HLS/DASH/DRM) | Yes (`PlayerView`) | `exoPlayer.release()` |

---

### 4. Step-by-Step Worked Examples

#### Example A: Audio Player (`AudioPlayerActivity.java` with `sample_audio.mp3` in `res/raw/`)
```java
public class AudioPlayerActivity extends AppCompatActivity {

    private MediaPlayer mediaPlayer;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_audio);

        mediaPlayer = MediaPlayer.create(this, R.raw.sample_audio);

        Button btnPlay = findViewById(R.id.btnPlay);
        Button btnPause = findViewById(R.id.btnPause);
        Button btnStop = findViewById(R.id.btnStop);

        btnPlay.setOnClickListener(v -> {
            if (mediaPlayer != null && !mediaPlayer.isPlaying()) mediaPlayer.start();
        });

        btnPause.setOnClickListener(v -> {
            if (mediaPlayer != null && mediaPlayer.isPlaying()) mediaPlayer.pause();
        });

        btnStop.setOnClickListener(v -> {
            if (mediaPlayer != null) {
                mediaPlayer.stop();
                mediaPlayer.release();
                mediaPlayer = MediaPlayer.create(this, R.raw.sample_audio);
            }
        });
    }

    @Override
    protected void onStop() {
        super.onStop();
        if (mediaPlayer != null) {
            mediaPlayer.release(); // Always free audio hardware when screen hides!
            mediaPlayer = null;
        }
    }
}
```

#### Example B: Video Player (`activity_video.xml` + Java `VideoView`)
```xml
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent">

    <VideoView
        android:id="@+id/videoView"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_gravity="center" />
</FrameLayout>
```
```java
VideoView videoView = findViewById(R.id.videoView);
Uri videoUri = Uri.parse("android.resource://" + getPackageName() + "/" + R.raw.promo_clip);

MediaController controller = new MediaController(this);
controller.setAnchorView(videoView);

videoView.setMediaController(controller);
videoView.setVideoURI(videoUri);
videoView.requestFocus();
videoView.start();
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Zero third-party library setup needed for local MP3/MP4 files; `MediaController` attaches Play/Pause/Seek sliders in 3 lines.
- **Disadvantages:** Calling `MediaPlayer.start()` before preparing crashes (`IllegalStateException`); basic `VideoView` lacks automatic quality switching on slow mobile data (`ExoPlayer` handles that).
- **Applications:** Music/meditation apps (`MediaPlayer` inside a Foreground `Service`), course video players (`VideoView` / `ExoPlayer`).

---

### 6. Exam Memory Hook
- **Audio Class:** `MediaPlayer.create(ctx, R.raw.clip)` -> `start()` -> `pause()` -> `stop()` -> **`release()`** (in `onStop()`!).
- **Video Pair:** **`VideoView`** + **`MediaController`** (`setAnchorView`, `setMediaController`, `setVideoURI`, `start`).
- **Raw Resource URI:** `"android.resource://" + getPackageName() + "/" + R.raw.clip`.""",
        "examTip": "Include both **`MediaPlayer`** (audio: `create`, `start`, `pause`, `release`) and **`VideoView` + `MediaController`** (video).",
    },
    {
        "id": "mad-22",
        "unitNumber": 6,
        "topics": ["Monetization Strategies"],
        "coreRelevance": 9,
        "primaryQuestion": "Evaluate different monetization strategies for an Android application with pros and cons, and recommend the best approach for a gaming app.",
        "sources": [
            ("Winter 2025", "Q.5 OR (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**App Monetization** is how developers earn steady money from their Android app after publishing it—paying back development time and funding future updates while keeping users happy. If you force annoying pop-up ads or charge too much upfront, users uninstall right away, so matching the **money model** to the **type of app** is key!

---

### 2. Detailed Explanation of Monetization Models

1. **Paid Apps (Pay Once to Download):**
   - Users pay a one-time price before installing (e.g., *Tasker*, *Nova Launcher Prime*).
   - **Pro:** Fast instant income and clean ad-free app. **Con:** Tiny buyer crowd since most Play Store users prefer free downloads!
2. **In-App Ads (Free App + Google AdMob):**
   - Free to download; earns money from showing **Banner Ads** (small bottom strip), **Interstitial Ads** (full screen between levels), **Native Ads**, and **Rewarded Video Ads** (watch a short ad for free rewards).
   - **Pro:** Works great with big free audiences. **Con:** Pushy full-screen ads irritate users; ad blockers reduce earnings.
3. **In-App Purchases (IAP via Google Play Billing):**
   - Free download where players buy digital items inside: **Consumables** (coins, gems), **Non-Consumables** (Remove Ads forever), and **Passes**.
   - **Pro:** Highest earning ceiling from dedicated fans. **Con:** Makes non-paying players quit if winning feels strictly "pay-to-win"!
4. **Freemium & Subscriptions:**
   - Core features are free; monthly/yearly subscriptions unlock pro features or ad-free streaming (*Spotify*, *Netflix*, *Dropbox*).
   - **Pro:** Steady predictable monthly income. **Con:** Low free-to-paid upgrade rate (~2–5%) and requires fresh content constantly.
5. **Sponsorship & Affiliate Links:**
   - Partnering with brands or earning referral commissions (e.g., a fitness app linking to Amazon workout gear).

#### Best Recommended Strategy for a Gaming App
- **Winner: Hybrid Freemium Model (In-App Purchases + Rewarded Video Ads)**
- **Why It Wins for Games (like *Subway Surfers*, *Free Fire*, *PUBG Mobile*):**
  1. **Zero Download Barrier:** Being **free** brings in millions of players fast!
  2. **Happy Ad Earnings (Rewarded Ads):** Letting crashed players **choose** to watch a 30s ad for *"1 Free Revive or 2x Coins"* earns ad revenue while making players feel rewarded instead of annoyed.
  3. **High-Value IAPs:** Selling cosmetic character skins, gem packs (**Consumables**), Battle Passes, and an optional *"Remove Pop-up Ads"* unlock earns big profits from loyal players without ruining fairness!

---

### 3. Strategy Comparison Table

| Strategy | How It Earns | Pros | Cons | Best App Type |
|---|---|---|---|---|
| **Paid Apps** | Upfront download fee | Instant cash; 100% ad-free | Very few installs | Niche pro tools (*Tasker*) |
| **In-App Ads (AdMob)** | Ad views & clicks | Huge user reach; free entry | Irritating if overused | Casual tools & mini games |
| **In-App Purchases (IAP)** | Buying gems, skins, unlocks | Huge income per loyal fan | Pay-to-win risk if unfair | **Mobile Games (*Free Fire*, *PUBG*)** |
| **Subscriptions / Freemium** | Monthly / yearly fees | Steady predictable income | Users cancel if bored | Streaming, Cloud, Fitness (*Spotify*, *Netflix*) |
| **Affiliate / Sponsor** | Brand deals & referral clicks | Clean, zero intrusive ads | Depends on buyer clicks | Deal apps, Fitness/News |

---

### 4. Step-by-Step Practical Gaming Funnel
1. **Free Entry (`Value First`):** Users download free and enjoy early levels ad-free so they get hooked first.
2. **Rewarded Video Prompt:** After losing a run, offer a helpful choice: *"Watch 1 video to keep playing!"*
3. **IAP Shop & Passes:** Offer ₹79 coin bundles, cool character outfits, and ₹199 *"Remove Ads Forever"*.
4. **Tune with Firebase Analytics:** Adjust prices regionally (₹50–₹200 in India vs. $1–$5 abroad) and track retention!

---

### 5. Advantages & Challenges of the Hybrid Model
- **Advantages:** Earns money from 100% of players—both free players (via optional Rewarded Ads) and VIP spenders (via IAPs)—while keeping ratings high!
- **Challenges:** Google Play charges a 15–30% fee on in-app purchases, and games must balance virtual coin economies carefully.

---

### 6. Exam Memory Hook
- **5 Models:** **Paid**, **In-App Ads**, **In-App Purchases (IAP)**, **Subscriptions**, **Freemium** (+ **Affiliate**).
- **4 Ad Formats:** **Banner**, **Interstitial**, **Native**, **Rewarded Video** (gamers love this one!).
- **3 IAP Types:** **Consumables** (coins), **Non-Consumables** (Remove Ads), **Subscriptions** (VIP Pass).
- **Gaming Verdict:** Always recommend **Hybrid Freemium (IAP + Rewarded Video Ads)**!""",
        "examTip": "Include a clean Pros/Cons comparison table and clearly recommend **Hybrid Freemium (IAP + Rewarded Video Ads)** for mobile gaming.",
    },
]
