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
**SQLite** is an embedded, open-source, lightweight, zero-configuration relational database engine built directly into the Android OS (`android.database.sqlite`). Unlike client–server databases (MySQL or PostgreSQL), SQLite runs serverless inside the application process and stores structured tabular data in a single private `.db` file located at `/data/data/<package_name>/databases/`, supporting ACID transactions and standard SQL.

---

### 2. Detailed Explanation

#### Core Classes in the Android SQLite Stack
1. **`SQLiteOpenHelper` (`android.database.sqlite.SQLiteOpenHelper`):**
   - Abstract helper class responsible for **creating** the database on first launch and **upgrading** its schema across app versions.
   - `onCreate(SQLiteDatabase db)`: Invoked automatically once when the database does not yet exist; runs `CREATE TABLE` DDL statements.
   - `onUpgrade(SQLiteDatabase db, int oldVersion, int newVersion)`: Invoked when `DATABASE_VERSION` increases to migrate or alter schema tables safely.
   - Provides thread-safe handles via `getWritableDatabase()` (for inserts/updates/deletes) and `getReadableDatabase()` (for read-only queries).
2. **`SQLiteDatabase`:**
   - Exposes high-level CRUD methods (`insert()`, `update()`, `delete()`, `query()`) as well as raw SQL execution (`execSQL()` for DDL statements and `rawQuery()` for parameterized `SELECT` queries).
3. **`ContentValues` (`android.content.ContentValues`):**
   - A strongly typed **key–value map** (`Map`-like container) where keys match exact database column names and values hold primitive types (`String`, `Integer`, `Double`, `Boolean`).
   - Used in `insert()` and `update()` so the database binds parameters safely, preventing **SQL injection** and type mismatches.
4. **`Cursor` (`android.database.Cursor`):**
   - An interface acting as a **scrollable read-only pointer** over rows returned by `query()` or `rawQuery()`.
   - Initially positioned *before* the first row (`position = -1`). Navigation methods include `moveToFirst()`, `moveToNext()`, `moveToPrevious()`, and `getCount()`.
   - Column extractors include `getColumnIndexOrThrow("col_name")`, `getInt()`, `getString()`, and `getDouble()`. Must always be closed with `cursor.close()` to prevent memory leaks.

#### Comparison of SQLite vs. Other Android Storage Options
| Criteria | SQLite Database | SharedPreferences | Internal File Storage |
| :--- | :--- | :--- | :--- |
| **Data Structure** | Relational tables, rows & columns | Small XML key–value pairs | Unstructured text or binary blobs |
| **Query Capability** | Full SQL (`WHERE`, `JOIN`, `ORDER BY`) | Key lookup only | Sequential file stream reading |
| **Ideal Dataset Size** | Medium to large structured datasets | Tiny config flags, session state | Documents, cached images, JSON files |
| **Location** | `/data/data/<pkg>/databases/` | `/data/data/<pkg>/shared_prefs/` | `/data/data/<pkg>/files/` |

---

### 3. Visual / Structured Element

#### SQLite Data Flow Architecture
```text
+-------------------+      ContentValues       +------------------------+
| Activity / UI     | -----------------------> | SQLiteOpenHelper       |
| (Java / Kotlin)   |                          | (onCreate / onUpgrade) |
+-------------------+                          +-----------+------------+
         ^                                                 |
         | Cursor rows                         getWritableDatabase() /
         | (moveToNext, getString)             getReadableDatabase()
         |                                                 v
+--------+----------+      query / insert      +------------------------+
| Data Model List   | <----------------------- | SQLiteDatabase         |
+-------------------+      update / delete     | (/databases/company.db)|
                                               +------------------------+
```

---

### 4. Step-by-Step Worked Example (`tblemployee` CRUD)

Below are the sequential steps to create table `tblemployee(emp_id, emp_name)` and perform **Insert, Retrieve, Update, and Delete** operations.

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

    // Step 1a: Create tblemployee table
    @Override
    public void onCreate(SQLiteDatabase db) {
        String createTableSQL = "CREATE TABLE " + TABLE_EMPLOYEE + " ("
                + COL_EMP_ID + " INTEGER PRIMARY KEY AUTOINCREMENT, "
                + COL_EMP_NAME + " TEXT NOT NULL)";
        db.execSQL(createTableSQL);
    }

    // Step 1b: Handle schema upgrades safely
    @Override
    public void onUpgrade(SQLiteDatabase db, int oldVersion, int newVersion) {
        db.execSQL("DROP TABLE IF EXISTS " + TABLE_EMPLOYEE);
        onCreate(db);
    }

    // Step 2: Insert employee details using ContentValues
    public long insertEmployee(String empName) {
        SQLiteDatabase db = this.getWritableDatabase();
        ContentValues values = new ContentValues();
        values.put(COL_EMP_NAME, empName);

        long newRowId = db.insert(TABLE_EMPLOYEE, null, values);
        db.close();
        return newRowId; // returns -1 if insertion failed
    }

    // Step 3: Retrieve all employee records using Cursor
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

    // Step 5: Delete an employee record by ID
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

#### Step 6: Invoke CRUD Operations inside `MainActivity`
```java
EmployeeDBHelper dbHelper = new EmployeeDBHelper(this);
long rowId = dbHelper.insertEmployee("Aarav Patel");     // Insert
List<String> list = dbHelper.getAllEmployees();          // Query via Cursor
dbHelper.updateEmployee((int) rowId, "Aarav K. Patel");  // Update
dbHelper.deleteEmployee((int) rowId);                    // Delete
```

---

### 5. Advantages, Disadvantages & Applications

- **Advantages:**
  - **Zero Administration:** No external database server, installation, or DBA setup required.
  - **ACID Compliant & Reliable:** Supports atomic commits and rollbacks even during unexpected power loss.
  - **Private & Secure by Default:** Stored inside the app sandbox, preventing unauthorized external access.
- **Disadvantages:**
  - **Main Thread Blocking (ANR Risk):** Large bulk writes or complex joins on the UI thread freeze the app; must be run on background threads or via Jetpack **Room**.
  - **Boilerplate Code:** Raw `Cursor` mapping requires manual column indexing and resource cleanup.
- **Applications:** Offline-first apps (notes, expense trackers, fitness logs, WhatsApp local message cache, contact directories).

---

### 6. Exam Memory Hook
- **4 Core Pillars:** `SQLiteOpenHelper` (schema lifecycle) -> `SQLiteDatabase` (engine) -> `ContentValues` (write key–value bag) -> `Cursor` (read pointer).
- **Cursor Loop Pattern:** Always check `if (cursor.moveToFirst())` followed by a `do { ... } while (cursor.moveToNext());` loop, then call `cursor.close()`.
- **Safe Queries:** Always pass `?` selection placeholders (`COL_EMP_ID + " = ?"`, `new String[]{id}`) instead of concatenating strings to avoid SQL injection.
- **Database Upgrade Rule:** Increment `DATABASE_VERSION` whenever table columns change so Android invokes `onUpgrade()`.
""",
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
An **Activity** (`android.app.Activity`) is a fundamental Android application component that provides a **single, focused interactive screen** with a user interface (such as a Login screen, Inbox list, or Payment checkout page). In real-life terms, if an Android app is a college building, each Activity is a dedicated room—and as the user navigates across screens (e.g., `HomeActivity -> ProductActivity -> PaymentActivity`), Android manages Activity transitions using a **back stack** and **7 lifecycle callback methods**.

---

### 2. Detailed Explanation

As users open, switch away from, rotate, or close screens, Android invokes specific **lifecycle callback hooks** so the app can initialize UI, pause heavy tasks, save unsaved edits, and release system resources cleanly.

#### The 7 Core Lifecycle Callback Methods
1. **`onCreate(Bundle savedInstanceState)`:**
   - Called once when the Activity is first instantiated by the OS.
   - Used for one-time initialization: binding XML UI via `setContentView(R.layout.activity_main)`, finding views, setting click listeners, and restoring transient state from `savedInstanceState`.
2. **`onStart()`:**
   - Invoked right after `onCreate()` (or after `onRestart()`). Makes the Activity **visible** to the user on screen, though not yet interactive.
   - Ideal for registering UI-linked BroadcastReceivers or preparing animations.
3. **`onResume()`:**
   - Places the Activity at the top of the foreground stack so it gains **focus and user interactivity**.
   - Remains in the **Resumed (Running)** state until another window (incoming call, notification dialog, or new Activity) takes focus.
   - Start camera previews, sensors, or media playback here.
4. **`onPause()`:**
   - First signal that the user is leaving the Activity (e.g., a transparent permission dialog pops up, leaving the Activity **partially visible**).
   - **Lightweight & fast work only:** pause video/animations, commit quick edits, release camera/GPS sensors so the incoming screen opens smoothly.
5. **`onStop()`:**
   - Called when the Activity becomes **completely invisible** (e.g., user opened another full-screen Activity or pressed the Home button).
   - Release heavy resources (network connections, database cursors) and persist unsaved drafts permanently.
6. **`onRestart()`:**
   - Triggered ONLY when an Activity that was stopped in the background (`onStop`) is brought back to the foreground (`onRestart() -> onStart() -> onResume()`).
7. **`onDestroy()`:**
   - Final callback before the Activity is removed from memory—either because the user pressed **Back** (`finish()`) or because Android changed configuration (e.g., screen rotation) or reclaimed RAM. Clean up threads and listeners here.

#### Callback Comparison Summary
| Callback | Visibility State | User Interactive? | Primary Purpose |
| :--- | :--- | :--- | :--- |
| `onCreate()` | Not yet visible | No | Inflate layout XML, initialize variables, restore `Bundle` |
| `onStart()` | Becoming visible | No | Register lightweight UI observers |
| `onResume()` | Fully visible (Foreground) | **Yes** | Start sensors, camera preview, live updates |
| `onPause()` | Partially visible | No | Pause animations/audio, save fast transient edits |
| `onStop()` | Hidden (Background) | No | Release heavy memory/DB/network objects |
| `onRestart()` | Hidden -> Visible | No | Refresh stale data before re-entering `onStart()` |
| `onDestroy()` | Destroyed / Terminated | No | Final thread shutdown and memory cleanup |

---

### 3. Visual / Structured Element

#### Complete Android Activity Lifecycle Flowchart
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
       |              (Foreground & Interactive)               |
       |                          |                            |
       |         Another Activity / Dialog takes focus         |
       |                          v                            |
       |                   +-------------+                     |
       |   User returns    |  onPause()  |                     |
       +-------------------+------+------+                     |
     (if still partially          |                            |
      visible)       Activity no longer visible                |
                                  v                            |
                           +-------------+  User navigates     |
                           |  onStop()   |  back to Activity --+
                           +------+------+
                                  |
             Activity finished or OS reclaims memory
                                  v
                           +-------------+
                           | onDestroy() |
                           +------+------+
                                  |
                                  v
                       [ Activity Shut Down ]
```

---

### 4. Step-by-Step Worked Example (`MainActivity.java`)

Consider an exam-note editor Activity that logs each lifecycle transition and safely preserves unsaved notes when minimized or rotated:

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

        // Restore text if Activity was recreated (e.g., screen rotation)
        if (savedInstanceState != null) {
            etNote.setText(savedInstanceState.getString(KEY_DRAFT, ""));
        }
        Log.d(TAG, "onCreate invoked");
    }

    @Override
    protected void onStart() {
        super.onStart();
        Log.d(TAG, "onStart invoked — UI becoming visible");
    }

    @Override
    protected void onResume() {
        super.onResume();
        Log.d(TAG, "onResume invoked — Activity interactive");
    }

    @Override
    protected void onPause() {
        super.onPause();
        Log.d(TAG, "onPause invoked — Pause timers/animations");
    }

    @Override
    protected void onStop() {
        super.onStop();
        // Save permanent data to SharedPreferences / DB here
        Log.d(TAG, "onStop invoked — Activity hidden in background");
    }

    @Override
    protected void onRestart() {
        super.onRestart();
        Log.d(TAG, "onRestart invoked — Returning from stopped state");
    }

    @Override
    protected void onSaveInstanceState(@NonNull Bundle outState) {
        super.onSaveInstanceState(outState);
        outState.putString(KEY_DRAFT, etNote.getText().toString());
    }

    @Override
    protected void onDestroy() {
        super.onDestroy();
        Log.d(TAG, "onDestroy invoked — Cleanup complete");
    }
}
```

**Observed Log Sequence when Opening -> Pressing Home -> Reopening -> Pressing Back:**
1. Open App: `onCreate() -> onStart() -> onResume()`
2. Press Home: `onPause() -> onStop()`
3. Reopen from Recents: `onRestart() -> onStart() -> onResume()`
4. Press Back Button: `onPause() -> onStop() -> onDestroy()`

---

### 5. Advantages, Disadvantages & Applications

- **Advantages:**
  - **Predictable Memory Management:** Allows Android OS to reclaim RAM cleanly from background screens without corrupting user data.
  - **Seamless Multitasking:** Users can jump from WhatsApp to a Phone Call and return smoothly without losing scroll position or form drafts.
  - **Decoupled Navigation:** Any app can launch an exposed Activity from another app via Intents.
- **Disadvantages:**
  - **Configuration Change Destruction:** Rotating the phone destroys and recreates the Activity (`onDestroy -> onCreate`), requiring `onSaveInstanceState` or `ViewModel` to avoid data loss.
- **Applications:** Every interactive mobile screen—Login pages, Shopping Carts, Music Player UIs, Settings screens, and Video Editors.

---

### 6. Exam Memory Hook
- **Exact 7-Method Order:** `onCreate` -> `onStart` -> `onResume` -> (`onPause` -> `onStop` -> [`onRestart` -> `onStart`]) -> `onDestroy`.
- **Symmetrical Pairs:** Think in pairs—**Entire Lifetime** (`onCreate` / `onDestroy`), **Visible Lifetime** (`onStart` / `onStop`), **Foreground Lifetime** (`onResume` / `onPause`).
- **Rule of Thumb:** Heavy cleanup and DB saves belong in `onStop()`, never heavy I/O inside `onPause()`.
- **Mandatory Super Call:** Always call `super.onXxx()` inside every overridden lifecycle method or Android throws `SuperNotCalledException`.
""",
        "examTip": "Draw the exact **7-callback lifecycle flowchart** including the **`onRestart()` loop** from `onStop()` back to `onStart()`, and explain when `onPause()` vs `onStop()` fires.",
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
A **Layout** in Android (`android.view.ViewGroup`) is an invisible structural container that defines the visual architecture and geometric positioning of interactive UI widgets (**Views** such as `TextView`, `EditText`, and `Button`) on the screen. Just as a **house blueprint** organizes furniture and rooms inside fixed walls, an Android XML layout inside `res/layout/` determines how components arrange, align, resize, and adapt across screen sizes.

---

### 2. Detailed Explanation

#### Major Layout Types Supported by Android
1. **`LinearLayout`:** Aligns child views sequentially in a single direction—either **horizontally** (row) or **vertically** (column).
2. **`RelativeLayout`:** Positions child views relative to **sibling views** (e.g., below a TextView) or relative to the **parent container edges** (e.g., aligned to bottom).
3. **`ConstraintLayout`:** Modern default layout connecting each widget with directional constraints, chains, and guidelines—keeping a **flat view hierarchy** for fast rendering.
4. **`FrameLayout`:** Simple single-frame placeholder designed to stack child views on top of each other (ideal for Fragment hosts or image badge overlays).
5. **`TableLayout`:** Organizes children into structured rows (`TableRow`) and aligned columns without visible grid borders.
6. **`ScrollView` & `HorizontalScrollView`:** Single-child scrollable container allowing users to scroll vertically or horizontally through tall forms.
7. **`GridLayout`:** Places views in a flexible rectangular matrix supporting row/column spanning.

#### Deep Dive: `LinearLayout` and Key Properties
- **`android:orientation`:** Mandatory structural attribute accepting `"vertical"` (top-to-bottom stack) or `"horizontal"` (left-to-right row).
- **`android:layout_weight`:** Assigns proportional importance to children along the orientation axis so space is divided cleanly (usually paired with `0dp` width or height).
- **`android:weightSum`:** Sets total weight cap on the parent `LinearLayout` (e.g., `weightSum="10"` with child weight `5` takes 50% space).
- **`android:gravity` vs. `android:layout_gravity`:** `gravity` aligns the **content inside** the View/container (`center`), whereas `layout_gravity` aligns the **View itself** inside its parent `LinearLayout`.

#### Deep Dive: `RelativeLayout` and Key Properties
- **Relative to Sibling Views:**
  - `android:layout_below="@id/tvTitle"` / `android:layout_above="@id/btnSubmit"`
  - `android:layout_toEndOf="@id/imgAvatar"` / `android:layout_toStartOf="@id/btnEdit"`
- **Relative to Parent Container:**
  - `android:layout_alignParentTop="true"` / `android:layout_alignParentBottom="true"`
  - `android:layout_centerInParent="true"` / `android:layout_centerHorizontal="true"`
- **Alignment with Sibling Edges:** `android:layout_alignBaseline`, `android:layout_alignStart`.

---

### 3. Visual / Structured Element

#### Comparison of Core Android Layouts
| Feature | `LinearLayout` | `RelativeLayout` | `ConstraintLayout` | `FrameLayout` |
| :--- | :--- | :--- | :--- | :--- |
| **Arrangement Style** | Single row or column | Relative to siblings/parent | Flexible constraint graph | Stacked (Z-axis overlay) |
| **Nesting Required?** | High (for 2D grids) | Moderate | **Flat (No nesting)** | Only holds 1 main view well |
| **Responsive Split** | `android:layout_weight` | Margins & parent align | Percentage bias & chains | Fixed `layout_gravity` |
| **Best Use Case** | Simple forms, button bars | Headers, cards with floating buttons | Complex responsive screens | Fragments, video overlays |

---

### 4. Step-by-Step Worked Examples (XML)

#### Example A: `LinearLayout` with Equal-Width Weighted Action Buttons
1. Set parent `orientation="vertical"` for the card and embed a horizontal `LinearLayout` row.
2. Set `android:layout_width="0dp"` and equal `android:layout_weight="1"` on both buttons so each spans exactly 50% width on any phone size.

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

#### Example B: `RelativeLayout` Header Card with Bottom-Aligned Footer Button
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

- **Advantages:**
  - **`LinearLayout`:** Extremely intuitive for lists, toolbars, and simple login/registration forms; `layout_weight` creates proportional spacing cleanly.
  - **`RelativeLayout`:** Eliminates unnecessary nested containers, positioning avatars beside text and footers at bottom edges cleanly.
- **Disadvantages:**
  - Deeply nested `LinearLayout`s with weights trigger double measurement passes (`O(2^n)` slow UI rendering).
  - `RelativeLayout` has two measure passes per layout cycle and can throw circular-dependency exceptions if sibling IDs reference each other cyclically.
- **Applications:** Navigation drawers, profile headers, equal-width button bars, login screens, and Fragment host containers.

---

### 6. Exam Memory Hook
- **Weight Formula Trick:** Whenever setting `android:layout_weight="1"` horizontally, set `android:layout_width="0dp"` (or `layout_height="0dp"` vertically) for exact proportional division.
- **4 `LinearLayout` Properties:** `orientation`, `layout_weight`, `weightSum`, `gravity`/`layout_gravity`.
- **4 `RelativeLayout` Properties:** `layout_below`, `layout_toEndOf`, `layout_alignParentBottom`, `layout_centerInParent`.
- **ViewGroup Role:** Every layout subclasses `ViewGroup`, forming the parent nodes of Android's View Hierarchy tree.
""",
        "examTip": "List at least 5 layout types, write **4 explicit XML attributes** (`android:orientation`, `layout_weight`, `layout_below`, `layout_alignParentBottom`), and show clean XML snippets.",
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
An **Intent** (`android.content.Intent`) is an asynchronous messaging object used to request an action from another Android application component (`Activity`, `Service`, or `BroadcastReceiver`) and transfer data payloads via Extras. In real-life terms, an **Intent acts like a restaurant waiter** carrying an order from your table (`MainActivity`) to the kitchen (`TargetActivity`), whereas a **BroadcastReceiver** (`android.content.BroadcastReceiver`) acts like a **school announcement loudspeaker**, passively listening for system-wide or app-specific event announcements (`onReceive()`).

---

### 2. Detailed Explanation

#### Types of Intents in Android
1. **Explicit Intent:**
   - Explicitly names the **exact target class** (`SecondActivity.class`) or package name to launch.
   - Used internally within the same app where component class names are known at compile time (e.g., Login screen -> Dashboard, passing `"username"` via `putExtra()`).
2. **Implicit Intent:**
   - Does **not** specify a target class name; instead declares a general **Action** (e.g., `Intent.ACTION_VIEW`, `Intent.ACTION_SEND`, `Intent.ACTION_DIAL`) and optional **Data URI**.
   - Android's OS resolver inspects `<intent-filter>` tags across all installed apps' `AndroidManifest.xml` files and opens the matching app (or shows an App Chooser).
3. **Broadcast Intent Types (Sent via `BroadcastReceiver`):**
   - **Normal Broadcast (`sendBroadcast()`):** Asynchronous event delivered simultaneously to all matching receivers in unspecified order.
   - **Ordered Broadcast (`sendOrderedBroadcast()`):** Delivered sequentially one receiver at a time according to `android:priority`, allowing high-priority receivers to modify data or abort propagation.

#### How Intents & Broadcast Receivers Work Together
1. **Event Creation:** The Android OS (e.g., `ACTION_AIRPLANE_MODE_CHANGED`, `BATTERY_LOW`, `SMS_RECEIVED`) or an app constructs an `Intent` carrying an Action string and optional extras.
2. **Broadcast Dispatch:** The sender calls `sendBroadcast(intent)` to publish the event across the Android message bus.
3. **Registration & Filtering (`IntentFilter`):** Receivers subscribe to specific Action strings either:
   - **Statically (Manifest-declared):** `<receiver>` + `<intent-filter>` inside `AndroidManifest.xml` (wakes app for allowed actions like `BOOT_COMPLETED`).
   - **Dynamically (Context-registered):** Calling `registerReceiver(receiver, filter)` inside `onStart()`/`onResume()` and unregistering in `onStop()`/`onDestroy()` (mandatory for most implicit system broadcasts since Android 8.0 Oreo API 26).
4. **Execution (`onReceive()`):** When the Intent matches the filter, Android invokes `onReceive(Context, Intent)` on the main thread (must finish within ~10 seconds to prevent ANR).

#### Explicit vs. Implicit Intent Comparison
| Parameter | Explicit Intent | Implicit Intent |
| :--- | :--- | :--- |
| **Target Specified?** | Yes (`TargetActivity.class`) | No (resolved dynamically via `Action` + `Data`) |
| **Primary Scope** | Within the same application | Across different installed applications |
| **Role of `<intent-filter>`** | Not required | Required on receiver/target Activity to advertise capability |
| **Typical Example** | `new Intent(this, HomeActivity.class)` | Open URL in browser (`Intent.ACTION_VIEW`) |

---

### 3. Visual / Structured Element

#### Broadcast Event Lifecycle Flow
```text
[Sender App / Android OS]
  Intent i = new Intent("com.example.ORDER_DELIVERED");
  i.putExtra("orderId", 1042);
  sendBroadcast(i);
           |
           v
+-----------------------------------+
| Android Broadcast Dispatcher      |
| Matches Action against IntentFilter|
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
// 1. Explicit Intent: Navigate internally with Extras
Intent explicitIntent = new Intent(MainActivity.this, DashboardActivity.class);
explicitIntent.putExtra("user_name", "Riya Shah");
startActivity(explicitIntent);

// 2. Implicit Intent: Open website using any installed Browser
Intent webIntent = new Intent(Intent.ACTION_VIEW, Uri.parse("https://www.gtu.ac.in"));
startActivity(webIntent);
```

#### Part B: Broadcasting & Receiving a Custom + System Event
**Step 1: Create `OrderStatusReceiver.java` extending `BroadcastReceiver`**
```java
package com.example.notifydemo;

import android.content.BroadcastReceiver;
import android.content.Context;
import android.content.Intent;
import android.widget.Toast;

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

**Step 2: Register Dynamically & Send Broadcast in `MainActivity.java`**
```java
private OrderStatusReceiver receiver = new OrderStatusReceiver();

@Override
protected void onStart() {
    super.onStart();
    IntentFilter filter = new IntentFilter(OrderStatusReceiver.ACTION_ORDER_SHIPPED);
    // Android 13+ (API 33) requires explicit export flag for dynamic receivers
    registerReceiver(receiver, filter, Context.RECEIVER_NOT_EXPORTED);
}

// Triggered on button click:
public void notifyOrderShipped() {
    Intent broadcastIntent = new Intent(OrderStatusReceiver.ACTION_ORDER_SHIPPED);
    broadcastIntent.setPackage(getPackageName()); // restricts delivery within app
    broadcastIntent.putExtra("order_id", "#ORD-708");
    sendBroadcast(broadcastIntent);
}

@Override
protected void onStop() {
    super.onStop();
    unregisterReceiver(receiver); // Prevent memory leaks
}
```

---

### 5. Advantages, Disadvantages & Applications

- **Advantages:**
  - **Loose Coupling:** Apps reuse system functionalities (Camera, Dialer, Email, Maps) without re-implementing them.
  - **Event-Driven Efficiency:** Apps react immediately to battery changes, incoming SMS (`SMS_RECEIVED`), Wi-Fi connectivity drops, or custom notifications without busy polling.
- **Disadvantages:**
  - **Security & Performance Restrictions:** Public broadcasts can leak sensitive extras unless scoped with `setPackage()` / `RECEIVER_NOT_EXPORTED`; API 26+ restricts static manifest broadcasts to preserve battery.
- **Applications:** Navigation between screens, "Share via WhatsApp/Gmail" sheets, OTP SMS auto-read receivers, offline-sync triggers on `CONNECTIVITY_CHANGE`, alarm schedulers.

---

### 6. Exam Memory Hook
- **Explicit vs. Implicit Rule:** **Explicit** = "I know the exact class (`B.class`)"; **Implicit** = "I know the action (`ACTION_VIEW`), Android picks the app".
- **3-Step Broadcast Pattern:** `sendBroadcast(intent)` -> `IntentFilter` match -> `BroadcastReceiver.onReceive(context, intent)`.
- **Android 8+ Restriction:** Most implicit broadcasts must be registered **dynamically** with `registerReceiver()` in Java/Kotlin and paired with `unregisterReceiver()`.
- **Data Passing:** Attach key–value extras using `intent.putExtra(key, value)` and retrieve via `getIntent().getStringExtra(key)`.
""",
        "examTip": "Cover **Explicit vs Implicit Intents** with Java code, then show **`sendBroadcast()` -> `IntentFilter` -> `BroadcastReceiver.onReceive()`**.",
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
**Android** is an open-source, **Linux-kernel-based mobile operating system** designed primarily for touchscreen smartphones, tablets, wearables (Wear OS), TVs (Android TV), and automotive systems. Initially created by Android Inc. and acquired by Google (commercialized under the **Open Handset Alliance — OHA** in 2007–2008), Android combines a customized Linux kernel, a hardware abstraction layer (HAL), native C/C++ libraries, the **Android Runtime (ART)**, and a Java/Kotlin Application Framework.

---

### 2. Detailed Explanation

#### Key Android Platform Features
1. **Open Source Ecosystem (AOSP):** Published under the permissive Apache 2.0 license, allowing OEMs (Samsung, Xiaomi, Pixel) and developers to inspect, customize, and distribute OS builds freely.
2. **Multi-Layer Security & Sandboxing:** Every app runs inside its own Linux User ID (UID) and isolated process sandbox, backed by granular runtime permissions (`CAMERA`, `LOCATION`, `SEND_SMS`).
3. **Rich Connectivity Stack:** Native APIs for 4G/5G cellular telephony, Wi-Fi Direct, Bluetooth / BLE, NFC contactless payments, and USB-OTG.
4. **Built-in SQLite & Storage Engines:** Embedded ACID-compliant SQLite engine alongside `SharedPreferences` and Scoped File Storage.
5. **Hardware & Multimedia Support:** Hardware-accelerated 2D/3D graphics (OpenGL ES, Vulkan), Camera2/CameraX APIs, `MediaPlayer`/`ExoPlayer`, GPS location, and motion sensors (accelerometer, gyroscope).
6. **Adaptive Responsive UI:** Declarative XML and Jetpack Compose layouts automatically scaling across phones, foldables, and tablets using `dp`/`sp` units and density buckets.
7. **Messaging & Notifications:** Interactive notification channels, SMS/MMS telephony, and Firebase Cloud Messaging push alerts.
8. **Application Component Architecture:** Four standardized building blocks (`Activity`, `Service`, `BroadcastReceiver`, `ContentProvider`) wired together via `Intent`s.

#### Android SDK Features & Developer Tools
1. **Core Class Libraries & Jetpack:** Standardized Java/Kotlin APIs for UI widgets, networking, SQLite, telephony, `WorkManager`, `Room`, and Navigation.
2. **Android Studio IDE & Layout Editor:** Official IDE featuring drag-and-drop visual XML previews, multi-device density previews, and live code refactoring.
3. **Android Debug Bridge (`adb`):** Versatile command-line client–server bridge to install `.apk` files, inspect `logcat` logs, copy files, and open device shells.
4. **Android Virtual Device (AVD) Emulator:** Hardware-accelerated virtual phones mimicking different API levels, RAM sizes, GPS coordinates, and incoming SMS/calls.
5. **Gradle Build System & R8 Shrinker:** Automates dependency resolution, resource compilation (`R.java`), code minification/obfuscation (`R8`/`ProGuard`), and `.aab` packaging.
6. **Android Profiler:** Real-time CPU, Memory heap, Network traffic, and Battery telemetry inspector.

---

### 3. Visual / Structured Element

#### Evolution of Android Versions (Milestones to Modern Releases)
| Version Name | Version Number | API Level | Key Milestone Features |
| :--- | :--- | :--- | :--- |
| **Cupcake** | Android 1.5 | API 3 | First named dessert release; on-screen soft keyboard & widgets |
| **KitKat** | Android 4.4 | API 19 | Immersive mode, experimental ART runtime, lower RAM support |
| **Oreo** | Android 8.0 | API 26 | Mandatory `NotificationChannel`, background execution limits, PIP |
| **Android 10** | Android 10.0 | API 29 | System-wide Dark Theme, Scoped Storage, gesture navigation |
| **Android 13 (Tiramisu)** | Android 13.0 | API 33 | Runtime `POST_NOTIFICATIONS` permission, per-app language settings |
| **Android 14 (Upside Down Cake)** | Android 14.0 | API 34 | Stronger background/foreground service declarations, partial photo access |
| **Android 15 (Vanilla Ice Cream)** | Android 15.0 | API 35 | Edge-to-edge UI enforcement, Private Space, improved foreground limits |

#### 5-Layer Android OS Stack Diagram
```text
+-----------------------------------------------------------------------+
|  5. System & User Applications (Dialer, Camera, WhatsApp, Custom Apps)|
+-----------------------------------------------------------------------+
|  4. Java / Kotlin API Framework (ActivityMgr, NotificationMgr, Views) |
+-----------------------------------------------------------------------+
|  3. Native C/C++ Libraries (SQLite, OpenGL ES) + Android Runtime (ART)|
+-----------------------------------------------------------------------+
|  2. Hardware Abstraction Layer (HAL: Camera, Audio, Bluetooth Drivers)|
+-----------------------------------------------------------------------+
|  1. Linux Kernel (Process/Memory/Power Mgmt, Wi-Fi, Security Sandbox) |
+-----------------------------------------------------------------------+
```

---

### 4. Step-by-Step Worked Example (Using Android SDK Tools)

A developer verifies a multi-version app workflow using core Android SDK tools:
1. **Configure SDK Targets in `app/build.gradle`:** Set `compileSdk 35`, `minSdk 24` (Android 7.0 coverage), and `targetSdk 35` so the compiler enables modern permissions while preserving backward compatibility.
2. **Build APK via Gradle CLI:**
   ```bash
   ./gradlew assembleDebug
   ```
3. **List Connected Devices & Emulators via ADB:**
   ```bash
   adb devices
   adb install app/build/outputs/apk/debug/app-debug.apk
   ```
4. **Inspect Runtime Lifecycle Logs via Logcat:**
   ```bash
   adb logcat -s LifecycleDemo:D
   ```

---

### 5. Advantages, Disadvantages & Applications

- **Advantages:**
  - **Massive Global Reach:** Over 70% smartphone market share across thousands of hardware devices.
  - **Flexible Distribution:** Google Play Store, enterprise MDMs, and direct `.apk` sideloading.
  - **Java/Kotlin Productivity:** Backed by official Jetpack libraries and rich open-source tooling.
- **Disadvantages:**
  - **Device & OS Fragmentation:** Varying screen sizes, vendor skins, and delayed OS updates require rigorous multi-API testing.
  - **Malware Exposure if Sideloaded:** Permissive distribution requires strict developer signing and Play Protect scanning.
- **Applications:** Consumer smartphones, Android TV entertainment hubs, automotive infotainment (`Android Auto`), smartwatches (`Wear OS`), and retail POS tablets.

---

### 6. Exam Memory Hook
- **Definition Formula:** **Android** = Open-Source **Linux Kernel** + **ART (Android Runtime)** + **Java/Kotlin Framework** governed by Google & **OHA**.
- **5 Layers Top-to-Bottom:** Apps -> Java API Framework -> Native C/C++ & ART -> HAL -> Linux Kernel.
- **Recent Versions Table:** Memorize **Android 13 (API 33)**, **Android 14 (API 34)**, **Android 15 (API 35)** alongside **Android 8 (API 26 NotificationChannels)** and **Android 10 (API 29 Dark Mode)**.
- **4 Core SDK Tools:** **Gradle** (build), **ADB** (device bridge/logcat), **AVD** (emulator), **Profiler** (performance monitor).
""",
        "examTip": "Include a clean **definition (Linux kernel + ART)**, **2+ recent Android versions with API levels**, **platform features**, and **SDK tools (ADB, AVD, Gradle)**.",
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
**`SharedPreferences`** (`android.content.SharedPreferences`) is a lightweight, built-in Android persistence API that stores primitive application data as **key–value pairs** inside a private XML file at `/data/data/<package_name>/shared_prefs/<file_name>.xml`. It is specifically designed for small user settings, configuration flags, and session state that must survive app restarts.

---

### 2. Detailed Explanation

#### How `SharedPreferences` Works Internally
1. **Retrieving a Handle:**
   - `getSharedPreferences("AppPrefs", Context.MODE_PRIVATE)`: Opens or creates a named XML preference file accessible across any Activity in the app.
   - `getPreferences(Context.MODE_PRIVATE)`: Opens an Activity-specific default preference file.
   - *(Note: `MODE_WORLD_READABLE` / `MODE_WORLD_WRITEABLE` were deprecated and banned for security reasons; `MODE_PRIVATE` restricts access strictly to your app UID.)*
2. **Writing via `SharedPreferences.Editor`:**
   - Call `prefs.edit()` to obtain an `Editor` instance and invoke typed setters: `putString()`, `putInt()`, `putBoolean()`, `putFloat()`, `putLong()`, or `remove(key)` / `clear()`.
3. **Committing Changes (`apply()` vs. `commit()`):**
   - **`editor.apply()` (Recommended):** Updates the in-memory `SharedPreferences` map immediately and writes XML to disk **asynchronously** in the background (no return value, prevents UI stutter).
   - **`editor.commit()`:** Writes to disk **synchronously** on the calling thread and returns `true`/`false`. Avoid calling on the Main UI thread unless immediate disk persistence confirmation is critical.
4. **Reading Data:** Call `prefs.getString("key", "default_value")`, `prefs.getBoolean("dark_mode", false)`, etc. Supplying a safe default prevents `NullPointerException` when the key does not yet exist.

#### When `SharedPreferences` Is More Suitable Than Internal or External Storage
- **Small Key–Value Configuration Settings:** User toggles such as Dark Mode enabled (`boolean`), notification sound ON/OFF, preferred language (`"en"`), or tutorial-completed flag (`isFirstLaunch`).
- **Lightweight User Session State:** Saving `"isLoggedIn" = true`, `"username"`, or user role without writing custom file parsers (`BufferedReader`/`FileInputStream`).
- **Instant Random-Access Lookup:** `SharedPreferences` caches parsed XML values in memory after first load, making repeated reads significantly faster than opening and parsing an Internal Storage text file (`openFileInput`) or querying External Storage (`MediaStore`/documents).
- **Zero Storage Permissions Required:** Unlike legacy External Storage, `SharedPreferences` requires **zero runtime permissions** and remains private inside the app sandbox.

---

### 3. Visual / Structured Element

#### Storage Comparison: SharedPreferences vs. Internal vs. External Storage
| Comparison Criterion | `SharedPreferences` | Internal File Storage | External Storage |
| :--- | :--- | :--- | :--- |
| **Data Format** | Primitive Key–Value pairs (XML) | Text, JSON, Images, Binary files | Large media (PDF, MP4, Photos) |
| **Ideal Data Size** | Bytes to a few Kilobytes | Kilobytes to Megabytes | Megabytes to Gigabytes |
| **Access API** | `getSharedPreferences()`, `Editor` | `openFileOutput()`, `openFileInput()` | `MediaStore`, Storage Access Framework |
| **Visibility / Sharing** | Strictly Private (`MODE_PRIVATE`) | Strictly Private to app | Shared / Visible to user & other apps |
| **Runtime Permission** | None required | None required | Scoped permissions (`READ_MEDIA_*` on newer OS) |
| **Best Example** | Login flag, theme mode, high score | Offline cached reports, app logs | Downloaded PDFs, camera photos |

---

### 4. Step-by-Step Worked Example (Save & Retrieve User Preferences)

Consider an app Settings & Login Session screen saving `"username"`, `"font_size"`, and `"dark_mode"`.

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
    private static final String KEY_FONT_SIZE = "font_size";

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

        // Step 1: Initialize SharedPreferences in private mode
        sharedPreferences = getSharedPreferences(PREF_NAME, Context.MODE_PRIVATE);

        // Step 2: Load previously saved values immediately on startup
        loadSavedSettings();

        // Step 3: Save new values on button click
        btnSave.setOnClickListener(v -> saveSettings());
    }

    private void saveSettings() {
        String name = etUsername.getText().toString().trim();
        boolean isDark = switchDarkMode.isChecked();

        // Step 4: Obtain Editor, put key-value pairs, and apply() asynchronously
        SharedPreferences.Editor editor = sharedPreferences.edit();
        editor.putString(KEY_USERNAME, name);
        editor.putBoolean(KEY_DARK_MODE, isDark);
        editor.putInt(KEY_FONT_SIZE, 16);
        editor.apply();

        Toast.makeText(this, "Settings Saved!", Toast.LENGTH_SHORT).show();
        loadSavedSettings();
    }

    private void loadSavedSettings() {
        // Retrieve with safe default values if keys are absent
        String savedName = sharedPreferences.getString(KEY_USERNAME, "Guest User");
        boolean isDark = sharedPreferences.getBoolean(KEY_DARK_MODE, false);
        int fontSize = sharedPreferences.getInt(KEY_FONT_SIZE, 14);

        etUsername.setText(savedName);
        switchDarkMode.setChecked(isDark);
        tvStatus.setText("User: " + savedName + " | Dark: " + isDark + " | Font: " + fontSize + "sp");
    }
}
```

---

### 5. Advantages, Disadvantages & Applications

- **Advantages:**
  - **Minimal Boilerplate:** Eliminates manual `FileOutputStream`, `BufferedWriter`, or SQL schema creation for simple settings.
  - **Built-in Type Safety & Defaults:** Supports direct typed reads (`getBoolean`, `getInt`, `getString`) with built-in fallback values.
  - **Automatic Persistence & Encryption Option:** Jetpack `EncryptedSharedPreferences` adds AES-256 encryption effortlessly when storing tokens.
- **Disadvantages:**
  - **Not for Large Data or Collections:** Storing large JSON strings or relational lists bloats XML parsing on app launch and slows startup.
  - **Plaintext XML by Default:** Rooted devices can inspect unencrypted XML files inside `/data/data/<pkg>/shared_prefs/`.
- **Applications:** Remembering "Keep me logged in", Light/Dark theme persistence, game sound ON/OFF, highest game score, language selection.

---

### 6. Exam Memory Hook
- **Write Sequence:** `getSharedPreferences(NAME, MODE_PRIVATE)` -> `.edit()` -> `.putXxx(key, val)` -> `.apply()`.
- **`apply()` vs `commit()`:** **`apply()`** = asynchronous (fast, void, preferred); **`commit()`** = synchronous (blocks thread, returns `boolean`).
- **Rule of Thumb vs File Storage:** Use **SharedPreferences** for small scalar key–value settings; use **Internal/External File Storage** for large binary files, documents, and images; use **SQLite** for relational multi-row tables.
- **Safe Reads:** Always pass a non-null fallback as the second parameter (`getString("user", "Guest")`).
""",
        "examTip": "Always mention **`MODE_PRIVATE`**, **`SharedPreferences.Editor`**, the difference between **`apply()` (async)** and **`commit()` (sync)**, and why it beats file I/O for small key–value flags.",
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
A **Menu** in Android is a standardized user-interface component used to organize secondary actions, navigation controls, and item-specific commands without cluttering the main screen canvas. Menus are typically defined declaratively as XML files inside `res/menu/` and inflated dynamically into an Activity's Action Bar, floating overlay, or anchor view.

---

### 2. Detailed Explanation

#### Three Types of Menus Supported in Android
1. **Options Menu (App Bar / Action Bar Menu):**
   - Primary menu for an Activity, displaying global app actions directly as Action Bar icons (`app:showAsAction="ifRoom"`) or tucked inside the three-dot overflow menu (`showAsAction="never"`).
   - Handled via `onCreateOptionsMenu()` and `onOptionsItemSelected()`.
2. **Context Menu (Long-Press / Contextual Action Mode):**
   - Appears when the user **long-presses** a UI widget or list row (such as selecting a specific diary note in a `ListView`/`RecyclerView`), offering item-targeted actions like *Edit* or *Delete*.
   - Implemented either as a floating Context Menu (`registerForContextMenu()`, `onCreateContextMenu()`, `onContextItemSelected()`) or modern **Contextual Action Bar (CAB)** (`ActionMode.Callback`).
3. **Popup Menu:**
   - A vertical modal menu explicitly **anchored below/beside a specific View** (such as a `...` More button inside a card), dismissing automatically when the user taps outside.
   - Triggered programmatically via `new PopupMenu(context, anchorView)` with `PopupMenu.OnMenuItemClickListener`.

#### DailyDiary Scenario Identification & Justification
- **Scenario:** *"DailyDiary app needs 'Create Notes', 'Edit Notes', and 'Delete Notes' options."*
- **Best Menu Choice & Justification:**
  - **Options Menu (Action Bar Menu)** is the ideal primary menu for **DailyDiary** because:
    1. `"Create Notes"` is a **global top-level action** unrelated to any single existing note—pinning it in the top App Bar (`showAsAction="always"` or `"ifRoom"`) gives single-tap accessibility from anywhere on the screen.
    2. While viewing or selecting a note, `"Edit Notes"` and `"Delete Notes"` sit cleanly alongside it in the App Bar / overflow menu (or alternatively via a **Context Menu** on long-press of a specific note in the diary list). Using an Options Menu keeps all three CRUD controls immediately discoverable and consistent with Material Design guidelines.

---

### 3. Visual / Structured Element

#### Comparison of the 3 Android Menu Types
| Feature | Options Menu | Context Menu (Floating / CAB) | Popup Menu |
| :--- | :--- | :--- | :--- |
| **Trigger Mechanism** | App Bar icons / `...` overflow tap | Long-press on registered View/Item | Direct tap on a specific anchor View |
| **Scope of Actions** | Global screen actions (Create, Search, Settings) | Item-specific actions (Edit/Delete row) | Local contextual options for one button/card |
| **Registration Call** | Built into `AppCompatActivity` | `registerForContextMenu(view)` | Instantiated inside `OnClickListener` |
| **Inflation & Click Callbacks** | `onCreateOptionsMenu()` & `onOptionsItemSelected()` | `onCreateContextMenu()` & `onContextItemSelected()` | `popup.getMenuInflater().inflate()` & `setOnMenuItemClickListener()` |

---

### 4. Step-by-Step Worked Example (`DailyDiary` Options & Context Menu)

#### Step 1: Define Menu Items in `res/menu/menu_diary.xml`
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

#### Step 2: Inflate Menu and Handle Events in `DiaryActivity.java`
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

        // Optional Context Menu registration for long-pressing any diary row
        ListView lvNotes = findViewById(R.id.lvNotes);
        registerForContextMenu(lvNotes);
    }

    // 1. Inflate Options Menu into the Action Bar
    @Override
    public boolean onCreateOptionsMenu(Menu menu) {
        getMenuInflater().inflate(R.menu.menu_diary, menu);
        return true;
    }

    // 2. Handle Options Menu Clicks
    @Override
    public boolean onOptionsItemSelected(@NonNull MenuItem item) {
        int id = item.getItemId();
        if (id == R.id.action_create_note) {
            Toast.makeText(this, "Opening New Diary Note...", Toast.LENGTH_SHORT).show();
            return true;
        } else if (id == R.id.action_edit_note) {
            Toast.makeText(this, "Editing Selected Note...", Toast.LENGTH_SHORT).show();
            return true;
        } else if (id == R.id.action_delete_note) {
            Toast.makeText(this, "Deleting Selected Note...", Toast.LENGTH_SHORT).show();
            return true;
        }
        return super.onOptionsItemSelected(item);
    }

    // Bonus: Context Menu callbacks for long-press Edit/Delete on list items
    @Override
    public void onCreateContextMenu(ContextMenu menu, View v, ContextMenu.ContextMenuInfo menuInfo) {
        super.onCreateContextMenu(menu, v, menuInfo);
        getMenuInflater().inflate(R.menu.menu_diary, menu);
        menu.setHeaderTitle("Diary Actions");
    }

    @Override
    public boolean onContextItemSelected(@NonNull MenuItem item) {
        if (item.getItemId() == R.id.action_delete_note) {
            Toast.makeText(this, "Context Delete Clicked", Toast.LENGTH_SHORT).show();
            return true;
        }
        return super.onContextItemSelected(item);
    }
}
```

---

### 5. Advantages, Disadvantages & Applications

- **Advantages:**
  - **Clean Screen Real Estate:** Keeps secondary actions neatly tucked inside the Action Bar overflow rather than crowding buttons onto small screens.
  - **Declarative XML Reuse:** Separating menu items into `res/menu/*.xml` enables easy localization and reuse across Activities/Fragments.
  - **Adaptive Action Bar Icons:** `app:showAsAction="ifRoom"` automatically promotes top actions into toolbar icons on wide screens.
- **Disadvantages:**
  - Overflow items hidden under the `...` icon have slightly lower discoverability than visible on-screen buttons.
- **Applications:** Notes/Diary apps (`Create`, `Edit`, `Delete`), Messaging apps (Contextual multi-select delete/archive), Media players (Popup playback speed/quality menu).

---

### 6. Exam Memory Hook
- **3 Menu Types:** **Options Menu** (App Bar), **Context Menu** (Long Press), **Popup Menu** (Anchored to a View).
- **Exact Callback Pairs:**
  - Options: `onCreateOptionsMenu()` + `onOptionsItemSelected()`
  - Context: `registerForContextMenu()` + `onCreateContextMenu()` + `onContextItemSelected()`
- **Key XML Attribute:** `app:showAsAction="ifRoom | always | never | withText"` controls whether an item appears as a toolbar icon or overflow item.
- **Return Value Rule:** Return `true` in `onOptionsItemSelected()` once an item click is handled so Android stops propagating the event.
""",
        "examTip": "Know all 3 menu types (**Options, Context, Popup**) and the exact callback pairs: **`onCreateOptionsMenu` + `onOptionsItemSelected`** (or `onCreateContextMenu` + `onContextItemSelected`).",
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
A **Dialog** in Android (`android.app.Dialog`) is a small, floating modal window overlaid on top of the current Activity to prompt the user for an immediate **confirmation decision**, **warning acknowledgement**, or **quick input** without navigating away from the current screen. Unlike a non-interactive `Toast` banner, a Dialog interrupts workflow until the user interacts with its buttons or dismisses it.

---

### 2. Detailed Explanation

#### Primary Uses of Dialogs in Android
- **Preventing Accidental Destructive Actions:** Confirming permanent account deletion, factory resets, or discarding unsaved form changes.
- **Structured Quick Input:** Collecting dates, times, or short text inputs (rename file, OTP prompt) without building an entire separate Activity.
- **Selection Prompts:** Allowing users to pick a single theme (`RadioButton`) or multiple filter tags (`CheckBox`) in place.

#### Types of Dialogs Supported in Android
1. **`AlertDialog` (`androidx.appcompat.app.AlertDialog`):**
   - Most versatile modal dialog containing a Title, Message (or single/multi-choice list), Icon, and up to three action buttons: **Positive** (`Yes` / `Confirm`), **Negative** (`No` / `Cancel`), and **Neutral** (`Later` / `Learn More`).
2. **`DatePickerDialog`:**
   - Pre-built calendar dialog allowing users to pick Day, Month, and Year safely via `OnDateSetListener`.
3. **`TimePickerDialog`:**
   - Clock dial/spinner dialog allowing users to choose Hour and Minute (12h/24h formats) via `OnTimeSetListener`.
4. **Custom Dialog (`Dialog` / `DialogFragment` / `BottomSheetDialog`):**
   - Custom XML layout inflated via `setContentView()` or `builder.setView(customView)` for specialized forms such as star-rating prompts or login popups.
5. **`ProgressDialog` *(Deprecated)*:**
   - Formerly used to block UI while loading; replaced in modern Android by inline **`ProgressBar`** inside custom layouts so users are not blocked unnecessarily.

#### Scenario Analysis: Account Deletion Confirmation
- **Best Suited Dialog Type:** **`AlertDialog`** is explicitly best suited because account deletion is a critical, irreversible yes/no user decision requiring clear warning text, prominent `"Yes"` (Positive) and `"No"` (Negative) action buttons, and instant `Toast` confirmation feedback without navigating to another screen.

---

### 3. Visual / Structured Element

#### Anatomy & Flow of an Android `AlertDialog`
```text
+--------------------------------------------------+
| [!]  Confirm Account Deletion   <-- Icon & Title |
+--------------------------------------------------+
| Are you sure you want to        <-- Message      |
| permanently delete your account?                 |
|                                                  |
|                 [ NO ]      [ YES ]              |
|             (Negative)    (Positive)             |
+------------------+------------+------------------+
                   |            |
                   v            v
          dialog.dismiss()   Perform Delete +
                             Toast("Account deleted successfully.")
```

#### Comparison of Android Dialog Types vs. Toast
| Component | User Interaction Required? | Typical Use Case | Lifecycle Handling |
| :--- | :--- | :--- | :--- |
| **`AlertDialog`** | Yes (Buttons / Choice list) | Delete confirmations, error alerts, app exit | Use `DialogFragment` or `Builder.show()` |
| **`DatePickerDialog` / `TimePickerDialog`** | Yes (Calendar / Clock UI) | Booking flights, DOB selection, reminders | Callback via `OnDateSetListener` |
| **Custom `Dialog`** | Yes (Custom widgets) | Feedback rating box, custom login prompt | Inflated via custom layout XML |
| **`Toast`** | **No** (Non-blocking overlay) | Brief feedback (*"Saved!"*, *"Deleted!"*) | Auto-fades (`LENGTH_SHORT` ~2s / `LENGTH_LONG` ~3.5s) |

---

### 4. Step-by-Step Worked Example (Account Deletion AlertDialog + Toast)

**Step 1:** Attach a click listener to the `"Delete Account"` button inside `SettingsActivity.java`.
**Step 2:** Configure `AlertDialog.Builder` with title, warning message, icon, and `setCancelable(false)` so the user must tap `"Yes"` or `"No"`.
**Step 3:** Attach `setPositiveButton("Yes", ...)` to execute account deletion and show `Toast.makeText(..., "Account deleted successfully.", Toast.LENGTH_SHORT).show()`.
**Step 4:** Attach `setNegativeButton("No", ...)` to dismiss the dialog safely via `dialog.dismiss()`.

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
        builder.setMessage("Are you sure you want to permanently delete your account? This action cannot be undone.");
        builder.setIcon(android.R.drawable.ic_dialog_alert);
        builder.setCancelable(false); // Prevent dismissal by tapping outside

        // Positive Button: Yes -> delete account & display Toast
        builder.setPositiveButton("Yes", (dialog, which) -> {
            performAccountDeletion();
            Toast.makeText(
                    ProfileSettingsActivity.this,
                    "Account deleted successfully.",
                    Toast.LENGTH_SHORT
            ).show();
        });

        // Negative Button: No -> dismiss dialog silently
        builder.setNegativeButton("No", (dialog, which) -> dialog.dismiss());

        AlertDialog dialog = builder.create();
        dialog.show();
    }

    private void performAccountDeletion() {
        // Clear user session data or trigger backend deletion API
    }
}
```

---

### 5. Advantages, Disadvantages & Applications

- **Advantages:**
  - **Context Preservation:** Keeps the user on the exact same Activity without pushing a new screen onto the back stack.
  - **Built-in Material Consistency:** `androidx.appcompat.app.AlertDialog` automatically matches the system Light/Dark theme.
  - **Prevents Costly Errors:** Acts as a friction checkpoint before irreversible actions.
- **Disadvantages:**
  - **Rotation Loss Warning:** Calling raw `builder.show()` without wrapping inside a **`DialogFragment`** can cause `WindowLeaked` exceptions or dialog disappearance when rotating the device.
  - **Interruptive if Overused:** Too many confirmation popups degrade user satisfaction.
- **Applications:** Logout/Account deletion warnings, session-timeout alerts, Birthday DatePicker forms, reminder TimePickers, network-offline notifications.

---

### 6. Exam Memory Hook
- **Builder Chain:** `new AlertDialog.Builder(this).setTitle(...).setMessage(...).setPositiveButton("Yes", ...).setNegativeButton("No", ...).show()`.
- **Toast Syntax:** `Toast.makeText(context, "Message", Toast.LENGTH_SHORT).show();` (Never forget `.show()`!).
- **Three Button Roles:** `Positive` (confirm primary action), `Negative` (cancel/dismiss), `Neutral` (secondary info like "Ask Later").
- **Best Practice:** Use `androidx.appcompat.app.AlertDialog` and dismiss clean via `dialog.dismiss()`.
""",
        "examTip": "Include `AlertDialog.Builder`, `setPositiveButton(\"Yes\", ...)` triggering `Toast.makeText(...).show()`, and `setNegativeButton(\"No\", dialog.dismiss())`.",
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
Android's **Telephony Library** (`android.telephony`) provides restricted, permission-protected APIs that enable applications to inspect cellular network states, read SIM metadata, manage phone calls, and send or intercept SMS/MMS messages. Its two centerpiece classes are **`TelephonyManager`** (for cellular/SIM hardware & call-state inspection) and **`SmsManager`** (for transmitting SMS text, multipart, and binary data messages over the carrier SMSC).

---

### 2. Detailed Explanation

#### Hardware Support Required for Android Telephony
For telephony APIs to function, a device relies on: (1) a **Cellular Modem (Baseband Processor)** managing 2G/3G/4G/5G radio signaling, (2) a **SIM Card** storing subscriber IMSI and carrier authentication keys, (3) **RF Antennas**, and (4) **SMSC (Short Message Service Center)** modem routing support.

#### `TelephonyManager` (`android.telephony.TelephonyManager`)
Obtained via `(TelephonyManager) getSystemService(Context.TELEPHONY_SERVICE)`. Used strictly for **read/monitor** operations (requires `<uses-permission android:name="android.permission.READ_PHONE_STATE" />`):
1. **`getSimOperatorName()`:** Returns the human-readable name of the SIM carrier operator (e.g., `"Jio"`, `"Airtel"`).
2. **`getNetworkCountryIso()`:** Returns the ISO-3166-1 alpha-2 country code of the current registered cellular network (e.g., `"in"`, `"us"`).
3. **`getSimState()`:** Reports SIM card readiness (`SIM_STATE_READY`, `SIM_STATE_ABSENT`, `SIM_STATE_PIN_REQUIRED`).
4. **`isNetworkRoaming()`:** Returns `true` if the device is currently roaming on a non-home carrier network.
5. **`getPhoneType()` / `getCallState()`:** Checks radio type (`PHONE_TYPE_GSM`, `PHONE_TYPE_CDMA`, `PHONE_TYPE_NONE`) and voice call status (`CALL_STATE_IDLE`, `CALL_STATE_RINGING`, `CALL_STATE_OFFHOOK`).
*(Note: On Android 10+ API 29, `getImei()` is restricted solely to privileged system/carrier apps for user privacy.)*

#### `SmsManager` (`android.telephony.SmsManager`)
Obtained via `SmsManager.getDefault()` (or `context.getSystemService(SmsManager.class)` on Android 12+ API 31). Requires dangerous runtime permission `<uses-permission android:name="android.permission.SEND_SMS" />`:
1. **`sendTextMessage(destAddr, scAddr, text, sentIntent, deliveryIntent)`:** Sends a standard text SMS (up to 160 GSM-7 characters) and optionally fires `PendingIntent` callbacks for sent/delivered status.
2. **`divideMessage(String text)`:** Automatically splits a long message (> 160 characters) into an `ArrayList<String>` of valid SMS segments.
3. **`sendMultipartTextMessage(destAddr, scAddr, parts, sentIntents, deliveryIntents)`:** Transmits multi-part messages returned by `divideMessage()` seamlessly.
4. **`sendDataMessage(destAddr, scAddr, destPort, data, sentIntent, deliveryIntent)`:** Sends raw binary `byte[]` payloads to a specified port for M2M / IoT control commands.

---

### 3. Visual / Structured Element

#### SMS & Telephony Architecture Flow
```text
+-------------------------------------------------------------------+
| Android Application Layer                                         |
|  - SmsManager.sendTextMessage(...)  [Needs SEND_SMS permission]   |
|  - TelephonyManager (SIM / Network) [Needs READ_PHONE_STATE]      |
+---------------------------------+---------------------------------+
                                  |
                                  v  Binder IPC
+-------------------------------------------------------------------+
| Telephony Framework & RIL (Radio Interface Layer)                 |
+---------------------------------+---------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
| Cellular Modem (Baseband) + SIM Card ---> Carrier Network / SMSC  |
+-------------------------------------------------------------------+
```

#### SMS vs. MMS Comparison
| Feature | SMS (`SmsManager`) | MMS (Multimedia Messaging) |
| :--- | :--- | :--- |
| **Content Type** | Text only (160 chars per segment) | Text + Images, Audio, Video |
| **Carrier Routing** | Carrier **SMSC** over cellular control channel | **MMSC** (requires active Mobile Data / APN) |
| **Android API** | `SmsManager` / `Intent.ACTION_SENDTO` | Content Providers / System Messaging Intents |

---

### 4. Step-by-Step Worked Example (Send SMS & Read Network Metadata)

#### Step 1: Declare Required Permissions in `AndroidManifest.xml`
```xml
<uses-feature android:name="android.hardware.telephony" android:required="false" />
<uses-permission android:name="android.permission.SEND_SMS" />
<uses-permission android:name="android.permission.READ_PHONE_STATE" />
```

#### Step 2: Check Runtime Permission, Inspect SIM via `TelephonyManager`, and Send SMS via `SmsManager`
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

        // Read network info safely using TelephonyManager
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

- **Advantages:**
  - **Offline Carrier Delivery:** Works purely over cellular GSM/LTE voice channels even without internet data connectivity.
  - **Direct Automation:** Apps can programmatically trigger emergency SOS alerts or carrier USSD/OTP flows when approved.
- **Disadvantages:**
  - **Strict Google Play Policy:** Google Play rejects non-default messaging apps requesting `SEND_SMS` or `READ_SMS` unless falling under exempt emergency/banking categories (use **SMS Retriever API** for normal OTP verification instead).
  - **Carrier Costs:** Sending SMS incurs standard telecom charges for users without unlimited plans.
- **Applications:** SOS emergency tracking apps, bank SMS alert verifiers, offline telemetry IoT alerts, Caller ID & spam detection apps (`TelephonyManager` call state).

---

### 6. Exam Memory Hook
- **`TelephonyManager` (3+ Methods):** `getSimOperatorName()`, `getNetworkCountryIso()`, `getSimState()`, `isNetworkRoaming()`, `getCallState()`.
- **`SmsManager` (3+ Methods):** `sendTextMessage()`, `divideMessage()`, `sendMultipartTextMessage()`, `sendDataMessage()`.
- **Mandatory Permissions:** `<uses-permission android:name="android.permission.SEND_SMS" />` + **Runtime check (`ActivityCompat.requestPermissions`)** on Android 6.0+.
- **Null `scAddress`:** Passing `null` as the 2nd parameter (`scAddress`) tells Android to automatically use the default carrier **SMSC** from the user's SIM.
""",
        "examTip": "Telephony & SMS appeared **3 times** across Winter 2025 & Summer 2026! Memorize 3+ methods each for `TelephonyManager` and `SmsManager`, plus the `SEND_SMS` runtime permission check.",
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
**Signing, Publishing, and Distributing** an Android application is the end-to-end release engineering pipeline that transforms source code into a verified, cryptographically signed binary (**Android App Bundle `.aab`** or **APK**) and delivers it safely to end users via channels like the **Google Play Store**, enterprise MDMs, or direct downloads. Android enforces digital signing on *every* installable package to verify developer authenticity and guarantee safe version upgrades.

---

### 2. Detailed Explanation

#### Stage 1: Application Preparation & Release Build
- Clean debugging remnants (`android:debuggable="false"`, strip verbose `Log.d()` statements) and swap sandbox API URLs to production endpoints.
- Configure `applicationId` (immutable unique Play Store ID), increment integer `versionCode` (for Play Store update checks), and update `versionName` (e.g., `"2.1.0"`).
- Enable **R8 / ProGuard** (`minifyEnabled true`, `shrinkResources true`) in `build.gradle` to obfuscate bytecode, remove unused classes/assets, and reduce download size.
- Package the app as an **Android App Bundle (`.aab`)**—Google Play's mandatory publishing format since 2021, which generates device-optimized Dynamic Delivery APKs per CPU ABI and screen density.

#### Stage 2: Cryptographic App Signing (Keystore & Play App Signing)
- Android prohibits installing unsigned apps. Developers generate a private **Upload Keystore (`.jks`)** containing an RSA/EC key pair (`Build -> Generate Signed Bundle / APK` in Android Studio).
- Under **Play App Signing** (recommended and enforced for `.aab` uploads), Google stores the master **App Signing Key** securely on cloud infrastructure, while the developer uses an **Upload Key** to sign submissions—allowing Upload Key reset if compromised.

#### Stage 3: Publishing on Google Play Console
- Register a Google Play Developer Console account, upload high-resolution icons, feature graphics, localized screenshots, privacy policy URL, and complete the **Data Safety** disclosure, **App Content Rating (IARC)**, and **Target API compliance** forms.
- Upload the signed `.aab` artifact and wait for automated malware scanning plus human **Play Policy Review**.

#### Stage 4: Testing Tracks & Controlled Distribution
- Release iteratively through Play Console tracks before reaching 100% of users:
  1. **Internal Testing:** Instant rollout to up to 100 QA testers.
  2. **Closed Testing (Alpha/Beta):** Targeted email groups / Google Groups to catch real-device crashes.
  3. **Open Testing:** Public opt-in Beta via Play Store listing.
  4. **Production Staged Rollout:** Gradual public rollout (`5% -> 20% -> 50% -> 100%`) monitored via Android Vitals crash rates; alternative distribution includes Enterprise private stores and direct `.apk` hosting.

---

### 3. Visual / Structured Element

#### End-to-End Release Pipeline & Challenges per Stage
```text
[1. Release Build] ---> [2. Digital Signing] ---> [3. Play Listing & Review] ---> [4. Tracks & Rollout]
  R8 shrink, .aab         .jks Upload Key +        Privacy/Data Safety,           Internal -> Closed ->
  versionCode++           Play App Signing         Policy Audit                   Open -> Staged (10->100%)
```

| Stage | Key Technical Actions | Potential Challenges & Mitigation |
| :--- | :--- | :--- |
| **1. Build & Optimization** | Enable R8, set `versionCode`, generate `.aab` | **Challenge:** R8 aggressively strips GSON/Retrofit model classes causing runtime `NullPointerException`.<br>**Fix:** Add `-keep` rules in `proguard-rules.pro`. |
| **2. Digital Signing** | Create `.jks` keystore; enroll Play App Signing | **Challenge:** Losing a local keystore permanently blocks app updates on legacy APKs.<br>**Fix:** Enroll in **Play App Signing** + back up keystore securely offline. |
| **3. Store Listing & Review** | Data Safety form, privacy policy, policy check | **Challenge:** Rejection due to sensitive permissions (`SEND_SMS`, background location) or outdated `targetSdkVersion`.<br>**Fix:** Remove unused permissions & adhere to current Target API deadlines. |
| **4. Distribution & Monitoring** | Staged rollout + Android Vitals ANR monitoring | **Challenge:** OEM-specific crashes (e.g., Xiaomi/Samsung battery savers) affecting specific devices.<br>**Fix:** Release via Internal/Closed beta first and use **Staged Rollout** with Halt capability. |

---

### 4. Step-by-Step Worked Example (Gradle Release Configuration)

Configuring `app/build.gradle` cleanly for a signed production `.aab` build with R8 minification:

```groovy
android {
    namespace "com.example.studynotes"
    compileSdk 35

    defaultConfig {
        applicationId "com.example.studynotes"
        minSdk 24
        targetSdk 35
        versionCode 4         // Must increase on every Play Store upload
        versionName "1.3.0"   // User-visible version string
    }

    signingConfigs {
        release {
            // Load credentials securely from keystore.properties, never hardcode passwords in Git
            storeFile file("../upload-keystore.jks")
            storePassword System.getenv("KEYSTORE_PWD")
            keyAlias "upload_key"
            keyPassword System.getenv("KEY_PWD")
        }
    }

    buildTypes {
        release {
            minifyEnabled true       // Activates R8 code shrinking & obfuscation
            shrinkResources true     // Strips unused drawables/layouts
            proguardFiles getDefaultProguardFile("proguard-android-optimize.txt"), "proguard-rules.pro"
            signingConfig signingConfigs.release
        }
    }
}
```
Generate the final Play-ready bundle via terminal:
```bash
./gradlew bundleRelease
# Outputs: app/build/outputs/bundle/release/app-release.aab
```

---

### 5. Advantages, Disadvantages & Applications

- **Advantages:**
  - **Reduced Download Size:** `.aab` Dynamic Delivery strips unused CPU/density binaries, cutting APK download size by ~15–35%.
  - **Cryptographic Integrity:** Guarantees users only install authentic, untampered updates from the verified publisher.
  - **Safe Staged Rollouts:** Catches production bugs at 5% exposure before impacting millions of devices.
- **Disadvantages:**
  - **Strict Compliance Overhead:** Mandatory Data Safety audits, 12-tester closed-testing rules for new personal accounts, and multi-day review delays.
- **Applications:** Publishing B2C consumer apps on Google Play, internal enterprise workforce apps via Managed Google Play, and regional OEM stores (Samsung Galaxy Store).

---

### 6. Exam Memory Hook
- **4 Release Stages:** **Prepare/Build (`.aab` + R8)** -> **Sign (`.jks` Keystore + Play App Signing)** -> **Publish (Console + Policy Review)** -> **Distribute (Internal/Beta/Staged Rollout)**.
- **Version Identity:** `versionCode` (strictly increasing integer used by OS/Store) vs. `versionName` (human string `"1.0.2"`).
- **Mandatory Artifact:** Always state **Android App Bundle (`.aab`)** is required for new Google Play submissions instead of raw universal `.apk`.
- **Top Challenges:** Lost Keystore, R8 stripping reflection models, Policy/Permission rejections, Device Fragmentation crashes.
""",
        "examTip": "Highlight **Android App Bundle (`.aab`)**, **Digital Keystore Signing**, **Testing Tracks (Internal/Closed/Open/Production)**, and **1 challenge per stage**.",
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
**`AndroidManifest.xml`** is the mandatory master XML configuration file located at the root of an Android application module (`app/src/main/AndroidManifest.xml`). It acts as the app's **identity card and blueprint for the Android OS, build tools, and Google Play Store**, declaring the app's package name, required permissions, hardware features, minimum OS compatibility, and every app component (`Activity`, `Service`, `BroadcastReceiver`, `ContentProvider`).

---

### 2. Detailed Explanation

#### Role & Importance of `AndroidManifest.xml`
- Before running a single line of Java/Kotlin code, the Android OS PackageManager reads the compiled manifest to determine **which screens exist**, **which home-launcher icon launches the app**, **what security permissions the user must grant**, and **which devices on Google Play are compatible**.

#### Key Structural Elements & Component Declarations
1. **Root `<manifest>` Element:**
   - Declares XML namespaces (`xmlns:android="http://schemas.android.com/apk/res/android"`) and binds the app's unique identity (`package` / Gradle `applicationId`).
2. **`<uses-permission>` & `<uses-feature>` Elements (Outside `<application>`):**
   - `<uses-permission>`: Requests OS access to protected APIs such as `INTERNET`, `CAMERA`, `ACCESS_FINE_LOCATION`, or `POST_NOTIFICATIONS`.
   - `<uses-feature>`: Signals Google Play filtering (e.g., `android.hardware.camera`, `required="false"` so tablets without cameras aren't blocked).
3. **`<application>` Container Element:**
   - Holds global app-wide metadata: `android:icon`, `android:label` (app name in launcher), `android:theme`, `android:allowBackup`, and custom `Application` class (`android:name`).
4. **The 4 Core Android Application Components (Inside `<application>`):**
   - **`<activity>`:** Registers every UI screen. Must declare `android:name`. On Android 12+ (API 31), any component containing an `<intent-filter>` *must* explicitly define `android:exported="true"` or `"false"`.
   - **`<intent-filter>` (Launcher & Deep Links):** Nested inside components to declare capabilities. The entry screen uses `MAIN` action + `LAUNCHER` category so it appears in the device app drawer.
   - **`<service>`:** Registers background/foreground services (e.g., music player, upload service) along with Android 14+ `android:foregroundServiceType`.
   - **`<receiver>`:** Declares statically registered `BroadcastReceiver`s (e.g., `BOOT_COMPLETED` listener).
   - **`<provider>`:** Registers `ContentProvider`s or `FileProvider`s specifying `android:authorities` and `android:exported="false"`.

---

### 3. Visual / Structured Element

#### Manifest Tag Hierarchy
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

#### Component Tags Summary Table
| XML Element | Android Component | Key Attributes |
| :--- | :--- | :--- |
| `<activity>` | UI Screen | `android:name`, `android:exported`, `android:screenOrientation` |
| `<service>` | Background Worker | `android:name`, `android:foregroundServiceType`, `android:exported` |
| `<receiver>` | Event Listener | `android:name`, `android:enabled`, `android:exported` |
| `<provider>` | Shared Data Store | `android:authorities`, `android:exported`, `android:grantUriPermissions` |
| `<uses-permission>` | Security Access | `android:name="android.permission.INTERNET"` |

---

### 4. Step-by-Step Worked Example (Complete Annotated Manifest)

```xml
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">

    <!-- 1. Security Permissions & Hardware Requirements -->
    <uses-permission android:name="android.permission.INTERNET" />
    <uses-permission android:name="android.permission.CAMERA" />
    <uses-feature android:name="android.hardware.camera" android:required="false" />

    <!-- 2. Global Application Metadata -->
    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:label="@string/app_name"
        android:theme="@style/Theme.Material3.DayNight">

        <!-- 3. Entry Point Activity (Visible in App Launcher) -->
        <activity
            android:name=".MainActivity"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>

        <!-- Secondary Internal Activity -->
        <activity
            android:name=".ProfileActivity"
            android:exported="false" />

        <!-- 4. Background Audio Service -->
        <service
            android:name=".AudioPlaybackService"
            android:exported="false" />

        <!-- 5. Broadcast Receiver for System Boot -->
        <receiver
            android:name=".ReminderBootReceiver"
            android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.BOOT_COMPLETED" />
            </intent-filter>
        </receiver>

        <!-- 6. ContentProvider (FileProvider for Camera Photo Sharing) -->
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

- **Advantages:**
  - **Centralized Security Auditing:** Users and Google Play can inspect every permission and entry point from one declarative XML file.
  - **Automatic Launcher & Deep-Link Wiring:** Enables OS integration ("Open with..." sheets) cleanly without code reflection.
  - **Device Filtering:** Play Store prevents incompatible downloads (e.g., NFC-only apps on non-NFC tablets).
- **Disadvantages:**
  - **Strict Startup Failure if Omitted:** Forgetting to declare an Activity inside `<application>` causes immediate `ActivityNotFoundException` at runtime.
  - **API 31+ Crash Rule:** Omitting `android:exported` on any component with an `<intent-filter>` halts Gradle compilation.
- **Applications:** Every Android APK/AAB requires exactly one merged `AndroidManifest.xml` to configure permissions, deep links, launcher entry points, and Firebase/AdMob metadata.

---

### 6. Exam Memory Hook
- **All 4 Components Inside `<application>`:** `<activity>`, `<service>`, `<receiver>`, `<provider>`.
- **Permissions Outside `<application>`:** `<uses-permission>` and `<uses-feature>` sit directly under `<manifest>`, *sibling* to `<application>`.
- **Launcher Filter Pair:** `action.MAIN` + `category.LAUNCHER` puts the app icon in the user's app drawer.
- **`android:exported` Rule (API 31+):** Mandatory on every component with an `<intent-filter>` (`true` for launcher/external hooks, `false` for internal-only components).
""",
        "examTip": "Show how `<application>` encloses all 4 Android components (`<activity>`, `<service>`, `<receiver>`, `<provider>`) plus `<uses-permission>` and `<intent-filter>`.",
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
A **View** (`android.view.View`) is the fundamental base building block for all visible user interface components in Android. Each `View` occupies a rectangular area on the screen and handles **measurement, layout, drawing**, and **touch/click event handling** (such as text labels, input boxes, buttons, checkboxes, and images), whereas `ViewGroup` is a subclass of `View` that acts as an invisible layout container for child Views.

---

### 2. Detailed Explanation

#### Common Universal View Properties
Every Android `View` requires `android:layout_width` and `android:layout_height` (commonly `"match_parent"`, `"wrap_content"`, or fixed `dp`), alongside optional properties like `android:id`, `android:padding`, `android:layout_margin`, and `android:visibility` (`visible`, `invisible`, `gone`).

#### Three Commonly Used Android Views in Detail

1. **`TextView` (`android.widget.TextView`):**
   - **Purpose:** Displays read-only formatted text labels, headings, paragraphs, or dynamic status text to the user.
   - **Unique Properties:**
     - `android:text`: Literal string or `@string/...` resource to display.
     - `android:textSize`: Font size strictly defined in scale-independent pixels (`sp`, e.g., `18sp`) so user accessibility font scaling works.
     - `android:textColor` & `android:textStyle`: Text hex color (`#1E293B`) and weight (`bold`, `italic`).
     - `android:maxLines` & `android:ellipsize="end"`: Limits long text lines cleanly with `...`.

2. **`EditText` (`android.widget.EditText`):**
   - **Purpose:** A direct subclass of `TextView` providing an editable text input box for forms, search bars, passwords, and numbers.
   - **Unique Properties:**
     - `android:hint`: Gray placeholder prompt that automatically disappears when the user types.
     - `android:inputType`: Configures soft keyboard layout and masking (`textEmailAddress`, `numberPassword`, `phone`, `textCapWords`).
     - `android:maxLength` & `android:imeOptions`: Caps input character count and sets keyboard action key (`actionSearch`, `actionDone`).

3. **`Button` (`android.widget.Button`):**
   - **Purpose:** Tactile push-button widget (another subclass of `TextView`) that triggers a user action when clicked.
   - **Unique Properties:**
     - `android:backgroundTint`: Applies Material fill color without stripping button elevation/ripple feedback.
     - `android:enabled`: Accepts `"true"` or `"false"` to disable submissions until form validation passes.
     - `app:cornerRadius` / `android:drawableStart`: Shapes rounded Material buttons and embeds leading icons cleanly.

*(Other common Views include `ImageView` [`android:src`, `android:scaleType`], `CheckBox`, `RadioButton`, `Spinner`, `Switch`, and `ProgressBar`.)*

---

### 3. Visual / Structured Element

#### Android `View` Class Hierarchy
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

#### Quick Reference Table: Unique Properties of 3 Views
| View Widget | Inherited Parent | 4 Signature XML Attributes | Key Java/Kotlin Method |
| :--- | :--- | :--- | :--- |
| **`TextView`** | `View` | `text`, `textSize` (`sp`), `textStyle`, `ellipsize` | `tv.setText("Hello")` |
| **`EditText`** | `TextView` | `hint`, `inputType`, `maxLength`, `imeOptions` | `et.getText().toString()` |
| **`Button`** | `TextView` | `text`, `backgroundTint`, `enabled`, `drawableStart` | `btn.setOnClickListener(...)` |

---

### 4. Step-by-Step Worked Example (Interactive Greeter XML + Java)

#### Step 1: Define `TextView`, `EditText`, and `Button` inside `res/layout/activity_greet.xml`
```xml
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:padding="20dp">

    <!-- 1. TextView Heading -->
    <TextView
        android:id="@+id/tvGreeting"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:text="Welcome Student"
        android:textColor="#0F172A"
        android:textSize="22sp"
        android:textStyle="bold" />

    <!-- 2. EditText User Input -->
    <EditText
        android:id="@+id/etStudentName"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="16dp"
        android:hint="Enter your name"
        android:inputType="textPersonName"
        android:maxLength="40" />

    <!-- 3. Button Trigger -->
    <Button
        android:id="@+id/btnGreet"
        android:layout_width="match_parent"
        android:layout_height="wrap_content"
        android:layout_marginTop="16dp"
        android:backgroundTint="#059669"
        android:text="Say Hello" />
</LinearLayout>
```

#### Step 2: Bind Views and Handle Click Event in `GreetActivity.java`
```java
TextView tvGreeting = findViewById(R.id.tvGreeting);
EditText etStudentName = findViewById(R.id.etStudentName);
Button btnGreet = findViewById(R.id.btnGreet);

btnGreet.setOnClickListener(v -> {
    String name = etStudentName.getText().toString().trim();
    if (!name.isEmpty()) {
        tvGreeting.setText("Hello, " + name + "!");
    } else {
        etStudentName.setError("Name cannot be blank");
    }
});
```

---

### 5. Advantages, Disadvantages & Applications

- **Advantages:**
  - **Built-in Accessibility & State Saving:** Native `EditText` and `TextView` automatically save input text on configuration changes when assigned an `android:id` and support screen readers via `contentDescription`.
  - **Zero Custom Drawing Overhead:** Developers compose rich forms rapidly from pre-tested OS widgets.
- **Disadvantages:**
  - Deeply nested view trees increase layout measure/draw time; large scrollable item lists must use **`RecyclerView`** rather than populating hundreds of standalone `TextView`s.
- **Applications:** Login screens, search headers, product detail cards, interactive calculators, registration forms.

---

### 6. Exam Memory Hook
- **`View` vs `ViewGroup`:** **`View`** = visible leaf widget user sees/taps (`Button`, `TextView`); **`ViewGroup`** = invisible layout parent (`LinearLayout`).
- **Measurement Units Rule:** Use **`sp`** (Scale-independent Pixels) for `textSize` and **`dp`** (Density-independent Pixels) for padding, margins, and widths.
- **Hierarchy Fact:** Both **`EditText`** and **`Button`** inherit directly from **`TextView`**, so both share `android:text`, `textSize`, and `textColor`.
- **`setError()` Bonus:** Built-in `et.setError("msg")` highlights invalid form fields cleanly without extra widgets.
""",
        "examTip": "Use `sp` for text sizes (`textSize`) and `dp` for margins/dimensions, and highlight `android:inputType` on `EditText`.",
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
Designing an interactive **Profile Edit Form** in Android involves combining responsive **`ViewGroup` containers** with structured input **`View` widgets** so users can comfortably upload an avatar and edit multi-field text information across varied phone screen heights without the soft keyboard hiding submit buttons.

---

### 2. Detailed Explanation

#### Part (i): Identification of Layout & Views Used
1. **Outer Container — `ScrollView` wrapping a vertical `LinearLayout`:**
   - **Why `ScrollView`?** When the user taps the *Bio* or *Mobile Number* box, Android opens the on-screen soft keyboard covering ~40% of the screen. Wrapping the vertical `LinearLayout` inside a `ScrollView` guarantees every field and the *"Save Profile"* button remains reachable on smaller devices.
   - **Why vertical `LinearLayout` inside?** Form inputs follow a clear top-to-bottom linear sequence with uniform spacing (`match_parent` width, `wrap_content` height).
2. **UI Views Mapped to Each Form Field:**
   - **Profile Picture:** `ImageView` (squared `110dp x 110dp` preview with `contentDescription`) + `"Change Photo"` `Button`.
   - **Form Section Labels:** `TextView` headings (`"Username"`, `"Email Address"`, `"Mobile Number"`, `"Bio"`).
   - **Username Input:** `EditText` with `android:inputType="textPersonName"`.
   - **Email Address Input:** `EditText` with `android:inputType="textEmailAddress"` (shows `@` key directly on soft keyboard).
   - **Mobile Number Input:** `EditText` with `android:inputType="phone"` and `android:maxLength="15"` (opens numeric dial-pad keyboard).
   - **Bio Information Input:** `EditText` with `android:inputType="textMultiLine"`, `android:minLines="4"`, and `android:gravity="top|start"` so multi-line paragraphs align cleanly at the top-left corner.
   - **Submit Action:** `Button` (`"Save Profile"`).

#### Component Mapping Table
| Form Requirement | Selected Android Component | Essential XML Attributes |
| :--- | :--- | :--- |
| Scrollable screen wrapper | `ScrollView` + `LinearLayout` | `android:orientation="vertical"`, `android:fillViewport="true"` |
| Profile Picture | `ImageView` + `Button` | `110dp x 110dp`, `scaleType="centerCrop"` |
| Username | `EditText` | `inputType="textPersonName"`, `hint` |
| Email Address | `EditText` | `inputType="textEmailAddress"` |
| Mobile Number | `EditText` | `inputType="phone"`, `maxLength="15"` |
| Bio Information | `EditText` | `inputType="textMultiLine"`, `minLines="4"`, `gravity="top|start"` |

---

### 3. Visual / Structured Element

#### Wireframe Blueprint of the Profile Edit Form
```text
+------------------------------------------+
|            Edit User Profile             |
|                                          |
|              [  (Avatar)  ]              |  <-- ImageView
|              [Change Photo]              |  <-- Button
|                                          |
|  Username:                               |
|  [ Aarav Patel                        ]  |  <-- EditText (textPersonName)
|  Email Address:                          |
|  [ aarav@example.com                  ]  |  <-- EditText (textEmailAddress)
|  Mobile Number:                          |
|  [ +91 98765 43210                    ]  |  <-- EditText (phone)
|  Bio:                                    |
|  [ Android developer passionate about  ] |  <-- EditText (textMultiLine,
|  [ clean UI & mobile systems.          ] |               minLines=4)
|                                          |
|  [            SAVE PROFILE            ]  |  <-- Button
+------------------------------------------+
   (Wrapped inside ScrollView for keyboard safety)
```

---

### 4. Step-by-Step Worked Example (Part ii: Complete `activity_edit_profile.xml`)

Save this layout inside `res/layout/activity_edit_profile.xml`:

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

        <!-- Profile Picture + Change Trigger -->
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

        <!-- Email Address -->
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

        <!-- Bio Information -->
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

        <!-- Submit Button -->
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

- **Advantages:**
  - **Keyboard-Adaptive Scrolling:** `ScrollView` prevents overlapping or clipped fields on compact phones or landscape mode.
  - **Smart Soft Keyboard UX:** Distinct `inputType` attributes immediately display numeric pads for phone numbers and `@` symbols for emails.
  - **Readable Visual Hierarchy:** Clear bold labels paired with spacious `20dp` margins reduce form fatigue.
- **Disadvantages:**
  - `ScrollView` supports only **one direct child** (which is why all widgets must sit inside a single inner `LinearLayout`).
- **Applications:** Account settings, onboarding KYC registration forms, LinkedIn/Instagram profile editors, e-commerce shipping address forms.

---

### 6. Exam Memory Hook
- **Container Choice Formula:** Always wrap vertical form `LinearLayout` inside a **`ScrollView`** (note: `ScrollView` holds *only 1 child*).
- **Exact `inputType` Quartet:**
  - Username -> `textPersonName`
  - Email -> `textEmailAddress`
  - Phone -> `phone`
  - Bio -> `textMultiLine` + `minLines="4"` + `gravity="top|start"`
- **Units Checklist:** `dp` for ImageView (`110dp`) and padding (`20dp`); `sp` for headings (`22sp`).
- **Accessibility Tip:** Never skip `android:contentDescription` on `ImageView`.
""",
        "examTip": "Choosing **`ScrollView` + `LinearLayout (vertical)`** and setting distinct **`android:inputType`** values (`textEmailAddress`, `phone`, `textMultiLine`) earns full practical marks.",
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
A **Content Provider** (`android.content.ContentProvider`) is one of Android's four foundational application components that manages access to a structured repository of application data and provides a **secure, standardized IPC interface** to share that data safely across different applications. Because each Android app runs in an isolated security sandbox, an external app cannot directly read another app's SQLite file; instead, it sends queries through a **`ContentResolver`** addressed by a uniform **`Content URI`**.

---

### 2. Detailed Explanation

#### Core Content Provider Architecture
1. **`ContentProvider` (Data Owner):** Encapsulates underlying storage (SQLite database, files, or cloud sync cache) and exposes 6 uniform CRUD methods: `query()`, `insert()`, `update()`, `delete()`, `getType()`, and `onCreate()`.
2. **`ContentResolver` (Client Proxy):** Any app wishing to read or modify external data obtains `getContentResolver()` from `Context` and calls `query()`, `insert()`, etc., delegating Binder IPC cleanly to the target provider.
3. **Content URI (`content://authority/path/id`):** Unique address identifying provider and table:
   - `content://` -> Mandatory scheme.
   - `authority` -> Globally unique provider name (e.g., `com.android.contacts`).
   - `path` -> Target table/entity (e.g., `contacts`, `data/phones`).
   - `id` -> Optional specific row ID.
4. **MIME Types (`getType()`):** Returns `vnd.android.cursor.dir/...` for multiple rows or `vnd.android.cursor.item/...` for a single row.

#### Built-in Native Content Providers in Android
| Built-in Provider Package / Class | Authority / Managed Data | Common Permission Needed |
| :--- | :--- | :--- |
| **`ContactsContract`** | Phone contacts, emails, display names, phone numbers | `READ_CONTACTS` / `WRITE_CONTACTS` |
| **`MediaStore`** | Shared images, audio tracks, videos, and downloads | `READ_MEDIA_IMAGES` / `AUDIO` / `VIDEO` |
| **`CalendarContract`** | User calendar events, schedules, and reminders | `READ_CALENDAR` / `WRITE_CALENDAR` |
| **`CallLog`** | Incoming, outgoing, and missed call histories | `READ_CALL_LOG` |
| **`UserDictionary`** | User-added custom autocomplete keyboard words | `READ_USER_DICTIONARY` |
| **`Settings.System`** | Device brightness, screen timeout, ringtone configuration | `WRITE_SETTINGS` |

#### Deep Dive: `ContactsContract` Content Provider
- `ContactsContract` exposes device address-book records cleanly across three normalized tables (`Contacts`, `RawContacts`, and `Data`) via predefined URIs like `ContactsContract.CommonDataKinds.Phone.CONTENT_URI`.
- Third-party apps (WhatsApp, Truecaller, Telegram) query `ContactsContract` through `ContentResolver.query()`, receiving a standard `Cursor` without ever needing direct SQL access to the Contacts database.

---

### 3. Visual / Structured Element

#### Cross-App Data Access via ContentProvider
```text
+-------------------------+        1. query(CONTENT_URI)        +-------------------------+
| Client App (e.g. App A) | ----------------------------------> | ContentResolver         |
| [Needs READ_CONTACTS]   |                                     | (Android Framework)     |
+-------------------------+                                     +------------+------------+
            ^                                                                |
            | 4. Returns Cursor                                   2. IPC     | Checks authority
            |    (Name, Number)                                   Binder     | & permissions
            |                                                                v
+-----------+-------------+        3. Reads SQLite              +------------+------------+
| SQLite / Contacts DB    | <---------------------------------- | ContactsProvider        |
| (Sandboxed Storage)     |                                     | (android.content.CP)    |
+-------------------------+                                     +-------------------------+
```

---

### 4. Step-by-Step Worked Example (Querying Contacts via `ContactsContract`)

**Step 1:** Declare the Contacts read permission in `AndroidManifest.xml` (and request at runtime on Android 6.0+):
```xml
<uses-permission android:name="android.permission.READ_CONTACTS" />
```

**Step 2:** Query `ContactsContract.CommonDataKinds.Phone.CONTENT_URI` using `ContentResolver` and iterate over the returned `Cursor`:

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
        String[] projection = {
                ContactsContract.CommonDataKinds.Phone.DISPLAY_NAME,
                ContactsContract.CommonDataKinds.Phone.NUMBER
        };

        Cursor cursor = resolver.query(
                phoneUri,
                projection,
                null,
                null,
                ContactsContract.CommonDataKinds.Phone.DISPLAY_NAME + " ASC"
        );

        if (cursor != null) {
            int nameCol = cursor.getColumnIndexOrThrow(
                    ContactsContract.CommonDataKinds.Phone.DISPLAY_NAME);
            int numCol = cursor.getColumnIndexOrThrow(
                    ContactsContract.CommonDataKinds.Phone.NUMBER);

            while (cursor.moveToNext()) {
                String name = cursor.getString(nameCol);
                String number = cursor.getString(numCol);
                contactList.add(name + " : " + number);
            }
            cursor.close();
        }
        return contactList;
    }
}
```

---

### 5. Advantages, Disadvantages & Applications

- **Advantages:**
  - **Enforced Cross-App Security:** Shares selected rows/columns safely via granular URI & read/write manifest permissions without breaking app sandboxing.
  - **Storage Abstraction:** Client apps use uniform `ContentResolver` APIs regardless of whether backing storage uses SQLite, files, or network APIs.
  - **Automatic UI Sync:** Supports `ContentObserver` so UI loaders refresh when underlying data updates.
- **Disadvantages:**
  - **Verbosity & IPC Overhead:** Writing a custom `ContentProvider` requires strict URI matching (`UriMatcher`) and MIME type handling.
- **Applications:** Messaging apps syncing device contacts, Photo pickers reading `MediaStore.Images`, Calendar sync integrations, Secure file sharing via `FileProvider`.

---

### 6. Exam Memory Hook
- **Communication Pair:** **Client** uses **`ContentResolver`** -> sends **`content://authority/path`** -> handled by **`ContentProvider`**.
- **6 Provider Methods:** `onCreate`, `query`, `insert`, `update`, `delete`, `getType`.
- **4+ Built-in Providers:** `ContactsContract`, `MediaStore`, `CalendarContract`, `CallLog`, `UserDictionary`, `Settings`.
- **Cursor Rule:** Never forget `cursor.close()` after `ContentResolver.query()`.
""",
        "examTip": "Explain **ContentResolver -> Content URI (`content://...`) -> ContentProvider**, list 4+ native providers (`ContactsContract`, `MediaStore`, `CalendarContract`, `CallLog`), and show a `ContentResolver.query()` snippet.",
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
A **Service** (`android.app.Service`) is an Android application component engineered to perform **long-running operations in the background** without presenting any direct user interface (such as playing music while the user switches apps, downloading large files, or tracking GPS routes). Unlike an `Activity`, a Service can continue running smoothly even after the user minimizes or closes the visible app UI.

---

### 2. Detailed Explanation

#### Differences Between Activity and Service in Android
| Dimension | `Activity` | `Service` |
| :--- | :--- | :--- |
| **1. User Interface** | Provides a visible interactive screen (XML layout + Views). | Has **no user interface**; runs headlessly in the background. |
| **2. Primary Purpose** | Handles direct user interaction and screen navigation. | Performs long-running background work (music playback, uploads, sync). |
| **3. Lifecycle Focus** | Driven by screen visibility (`onResume`, `onPause`, `onStop`). | Driven by start/bind commands (`onStartCommand`, `onBind`). |
| **4. Triggering Calls** | Launched via `startActivity(intent)`. | Started via `startService()`, `startForegroundService()`, or `bindService()`. |

*(Critical Implementation Note: Both Activity and Service execute on the application's **Main Thread** by default! Heavy network or file operations inside a Service must still spawn a background thread/Executor/Coroutine to prevent ANR.)*

#### Three Categories of Android Services
1. **Foreground Service:** Performs operations directly noticeable by the user (music player, workout tracker). Must display a non-dismissible status-bar notification via `startForeground(id, notification)`.
2. **Background Service:** Invisible operation running without a notification; heavily restricted since Android 8.0 (Oreo)—modern apps schedule deferrable background jobs using **`WorkManager`**.
3. **Bound Service:** Offers a client–server interface (`IBinder`) enabling Activities or external apps to call methods and receive real-time results from the Service until all clients unbind.

#### Detailed Service Lifecycle Callbacks
1. **Started Service Path (`startService()`):**
   - `onCreate()`: Executed once when the Service is initially created (skipped if already running).
   - `onStartCommand(Intent, flags, startId)`: Executed on **every** `startService()` request. Must return a restart flag:
     - `START_STICKY`: OS recreates the Service if killed for RAM (with `null` Intent) — ideal for music players.
     - `START_NOT_STICKY`: OS does *not* auto-restart — ideal for periodic checks.
     - `START_REDELIVER_INTENT`: Recreates and replays the exact last Intent — ideal for file downloads.
   - Runs continuously until calling `stopSelf()` internally or `stopService()` externally.
   - `onDestroy()`: Final callback releasing threads, audio players, and WakeLocks.
2. **Bound Service Path (`bindService()`):**
   - `onCreate()` -> `onBind(Intent)` (returns an `IBinder` interface) -> Active Bound State -> `onUnbind()` (when all clients disconnect) -> Optional `onRebind()` -> `onDestroy()`.

---

### 3. Visual / Structured Element

#### Dual-Branch Android Service Lifecycle Diagram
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
     [ Service Running ]                     [ Clients Interact ]
               |                                 (via IBinder)
               | stopSelf() /                          |
               | stopService()               All clients unbindService()
               v                                       v
               |                               +---------------+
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
                         [ Service Terminated ]
```

---

### 4. Step-by-Step Worked Example (`MusicPlayerService.java`)

**Step 1:** Register the Service inside `AndroidManifest.xml`:
```xml
<service
    android:name=".MusicPlayerService"
    android:exported="false" />
```

**Step 2:** Implement `MusicPlayerService` overriding `onCreate`, `onStartCommand`, `onBind`, and `onDestroy`:
```java
package com.example.servicedemo;

import android.app.Service;
import android.content.Intent;
import android.media.MediaPlayer;
import android.os.IBinder;
import android.widget.Toast;
import androidx.annotation.Nullable;

public class MusicPlayerService extends Service {

    private MediaPlayer mediaPlayer;

    @Override
    public void onCreate() {
        super.onCreate();
        // Called once when Service is created
        mediaPlayer = MediaPlayer.create(this, R.raw.background_track);
        mediaPlayer.setLooping(true);
    }

    @Override
    public int onStartCommand(Intent intent, int flags, int startId) {
        Toast.makeText(this, "Music Service Started", Toast.LENGTH_SHORT).show();
        if (mediaPlayer != null && !mediaPlayer.isPlaying()) {
            mediaPlayer.start();
        }
        // Recreate automatically if killed due to low memory
        return START_STICKY;
    }

    @Nullable
    @Override
    public IBinder onBind(Intent intent) {
        // Return null because this is a purely Started Service (not Bound)
        return null;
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
startService(new Intent(this, MusicPlayerService.class)); // Triggers onCreate + onStartCommand
stopService(new Intent(this, MusicPlayerService.class));  // Triggers onDestroy
```

---

### 5. Advantages, Disadvantages & Applications

- **Advantages:**
  - **Continuous Background Execution:** Continues media playback or upload sync smoothly even when users switch apps.
  - **IPC Capability:** Bound Services expose safe APIs for multi-screen or multi-app state sharing.
- **Disadvantages:**
  - **Main-Thread Trap:** Running CPU/network loops directly inside `onStartCommand()` triggers an **ANR** crash within 5–10 seconds unless wrapped in background threads.
  - **Strict Modern Limits:** Android 8+ kills idle background Services rapidly; use **`WorkManager`** for scheduled background jobs.
- **Applications:** Spotify/YouTube Music foreground playback, Google Maps turn-by-turn GPS navigation, WhatsApp media download sync.

---

### 6. Exam Memory Hook
- **2 Golden Differences:** (1) Activity has a **UI** / Service has **no UI**; (2) Activity stops when minimized (`onStop`), Service persists in the background.
- **Two Service Paths:** **Started** (`onCreate -> onStartCommand -> onDestroy`) vs. **Bound** (`onCreate -> onBind -> onUnbind -> onDestroy`).
- **`onStartCommand()` Flags:** `START_STICKY` (restart with null intent), `START_NOT_STICKY` (don't restart), `START_REDELIVER_INTENT` (restart + replay intent).
- **Important Trap:** Services run on the **Main Thread** by default — spawn worker threads for heavy I/O!
""",
        "examTip": "Draw BOTH branches side-by-side (**Started Service: `onStartCommand`** vs **Bound Service: `onBind`/`onUnbind`**) and note that Services share the main thread unless threaded.",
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
**Frame-by-Frame Animation** (also known as **Drawable Animation**) is an Android animation technique that creates the illusion of motion by displaying a rapid sequence of pre-drawn image frames (drawables) in order—exactly like flipping pages of a cartoon **flipbook** or playing a GIF. It is managed declaratively via an `<animation-list>` XML file and controlled programmatically using the **`AnimationDrawable`** class.

---

### 2. Detailed Explanation

#### Core Components & Attributes
1. **Frame Assets (`res/drawable/`):** Individual `.png`, `.jpg`, or `.xml` vector drawables representing sequential keyframes of motion (e.g., `walk_1.png`, `walk_2.png`, `walk_3.png`, `walk_4.png`).
2. **XML Container (`<animation-list>`):** Stored inside `res/drawable/<anim_name>.xml` rather than `res/anim/`.
   - **`android:oneshot`:** Set to `"false"` to repeat continuously in an infinite loop, or `"true"` to play the sequence once and pause on the last frame.
   - **Child `<item>` Tags:** Each frame specifies `android:drawable="@drawable/..."` and `android:duration="150"` (display duration in milliseconds before advancing).
3. **`AnimationDrawable` Class (`android.graphics.drawable.AnimationDrawable`):**
   - Assigned as the `ImageView`'s `background` (`setBackgroundResource`) or `src`.
   - Controlled via **`start()`**, **`stop()`**, and **`isRunning()`**.
4. **Lifecycle Timing Rule:** Never call `animationDrawable.start()` inside `Activity.onCreate()` because the View is not yet attached to the window! Always start it inside a button `OnClickListener` or override `onWindowFocusChanged(boolean hasFocus)` (or `view.post()`).

---

### 3. Visual / Structured Element

#### Comparison of Android Animation Families
| Feature | Frame-by-Frame (`AnimationDrawable`) | Tween / View Animation (`res/anim`) | Property Animation (`ObjectAnimator`) |
| :--- | :--- | :--- | :--- |
| **Mechanism** | Swaps pre-drawn bitmap/vector frames sequentially | Interpolates alpha, scale, translate, rotate | Mutates actual object properties smoothly |
| **XML Root & Folder** | `<animation-list>` in **`res/drawable/`** | `<alpha>`, `<scale>`, `<translate>`, `<rotate>` in **`res/anim/`** | `<objectAnimator>` in `res/animator/` |
| **Key Java Class** | `AnimationDrawable` | `Animation` + `AnimationUtils` | `ObjectAnimator` / `AnimatorSet` |
| **Best Use Case** | Character walk cycles, loading spinners, flame/coin sprites | Splash logo fades, button bounces, screen slides | Interactive drag animations, complex UI choreography |

#### Frame Sequencing Timeline
```text
[walk_1.png] --(150ms)--> [walk_2.png] --(150ms)--> [walk_3.png] --(150ms)--> [walk_4.png]
     ^                                                                             |
     +------------------ Loop back immediately if android:oneshot="false" ---------+
```

---

### 4. Step-by-Step Worked Example (Animated Character / Traffic Signal)

#### Step 1: Place Frame Drawables in `res/drawable/`
Place four sequential PNG/Vector drawables inside `res/drawable/`: `signal_red`, `signal_yellow`, `signal_green`.

#### Step 2: Create `res/drawable/traffic_animation.xml`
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

#### Step 3: Place an `ImageView` & Control Buttons in `activity_frame_anim.xml`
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

#### Step 4: Bind & Control `AnimationDrawable` in `FrameAnimActivity.java`
```java
package com.example.animdemo;

import android.graphics.drawable.AnimationDrawable;
import android.os.Bundle;
import android.widget.Button;
import android.widget.ImageView;
import androidx.appcompat.app.AppCompatActivity;

public class FrameAnimActivity extends AppCompatActivity {

    private AnimationDrawable signalAnim;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_frame_anim);

        ImageView ivSignal = findViewById(R.id.ivSignal);
        Button btnToggleAnim = findViewById(R.id.btnToggleAnim);

        // Attach the <animation-list> resource and obtain AnimationDrawable handle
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

    // Optional: Auto-start safely after window gains focus (never in onCreate!)
    @Override
    public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus && signalAnim != null) {
            signalAnim.start();
        }
    }
}
```

---

### 5. Advantages, Disadvantages & Applications

- **Advantages:**
  - **Zero Math / Physics Coding:** Any artistic sprite sequence designed by graphic designers plays immediately without writing interpolation code.
  - **Precise Per-Frame Timing:** Individual `<item>` tags allow customized millisecond holds per frame.
- **Disadvantages:**
  - **High Memory Footprint (`OutOfMemoryError` Risk):** Loading dozens of large high-res bitmaps simultaneously consumes significant RAM compared to vector/tween or Lottie animations.
  - **APK Size Bloat:** Numerous PNG assets enlarge app binary size unless optimized as Vector Drawables or WebP.
- **Applications:** Pre-loader spinners, 2D game character walk/jump sprites, onboarding illustration loops, animated status badges.

---

### 6. Exam Memory Hook
- **Folder Warning:** `<animation-list>` goes inside **`res/drawable/`**, NOT `res/anim/`!
- **Key Tags & Class:** `<animation-list android:oneshot="false">` -> `<item android:drawable="..." android:duration="..." />` -> Java class **`AnimationDrawable`**.
- **Lifecycle Caution:** Never call `anim.start()` in `onCreate()`; start inside `onWindowFocusChanged(true)` or a button click.
- **Toggle Methods:** `start()`, `stop()`, and `isRunning()`.
""",
        "examTip": "Memorize the XML root tag **`<animation-list>`** (`android:oneshot`, `android:duration`) and the Java class **`AnimationDrawable`**.",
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
**Tween Animation** (also called **View Animation**) is a lightweight Android animation mechanism that generates motion automatically by mathematically calculating **intermediate frames ("in-betweening")** between a starting visual state and an ending visual state over a specified duration. Stored as XML definitions inside **`res/anim/`** and loaded via **`AnimationUtils`**, Tween Animations transform a View's transparency, scale, position, or rotation without requiring multiple bitmap images.

---

### 2. Detailed Explanation

#### The Four Core Types of Tween Animations
1. **Alpha Animation (`<alpha>`):**
   - Smoothly animates a View's **transparency / opacity** between `0.0` (completely invisible) and `1.0` (fully opaque).
   - Key Attributes: `android:fromAlpha`, `android:toAlpha`, `android:duration`.
   - Use Case: Splash-screen logo fade-in or snackbar fade-out.
2. **Scale Animation (`<scale>`):**
   - Enlarges or shrinks a View along its **X and Y axes** around a specified pivot anchor.
   - Key Attributes: `android:fromXScale`, `android:toXScale`, `android:fromYScale`, `android:toYScale`, `android:pivotX="50%"`, `android:pivotY="50%"`.
   - Use Case: Zoom-in pop effect when liking an Instagram post or emphasizing a card.
3. **Translate Animation (`<translate>`):**
   - Moves (slides) a View horizontally and/or vertically across screen coordinates.
   - Key Attributes: `android:fromXDelta`, `android:toXDelta`, `android:fromYDelta`, `android:toYDelta` (supports `dp` or percentage `%p` of parent).
   - Use Case: Slide-in drawer panel or screen transition swipe.
4. **Rotate Animation (`<rotate>`):**
   - Spins a View clockwise or counterclockwise around an anchor pivot point.
   - Key Attributes: `android:fromDegrees`, `android:toDegrees`, `android:pivotX="50%"`, `android:pivotY="50%"`, `android:repeatCount="infinite"`.
   - Use Case: Refresh icon spin or spinning loading wheel.

*(Additional Tween Controls: Multiple tween tags can run simultaneously or sequentially inside a composite **`<set>`** tag, and timing curves can be customized using **Interpolators** like `@android:anim/accelerate_decelerate_interpolator` or `bounce_interpolator`. Note that Tween animation only transforms visual rendering—the clickable hit-box remains at the original coordinates unless using Property Animation `ObjectAnimator`.)*

---

### 3. Visual / Structured Element

#### Summary Matrix of Tween Animation Types (`res/anim/`)
| Tween Type | XML Tag | Transformation Applied | Key XML Attributes |
| :--- | :--- | :--- | :--- |
| **Alpha** | `<alpha>` | Opacity fade (`0.0` <-> `1.0`) | `fromAlpha`, `toAlpha`, `duration` |
| **Scale** | `<scale>` | Resize width & height | `fromXScale`, `toXScale`, `pivotX`, `pivotY` |
| **Translate** | `<translate>` | Slide X / Y position | `fromXDelta`, `toXDelta`, `fromYDelta`, `toYDelta` |
| **Rotate** | `<rotate>` | Angular rotation (degrees) | `fromDegrees`, `toDegrees`, `pivotX`, `pivotY` |
| **Composite** | `<set>` | Combines multiple animations | `shareInterpolator`, `startOffset` |

---

### 4. Step-by-Step Worked Example (Explaining **Rotate + Scale** Tween Animation)

Below is a detailed working example creating a smooth **360-degree Spin & Bounce Rotate Animation** (`Rotate` highlighted with `<rotate>`) applied to an app logo `ImageView`.

#### Step 1: Create `res/anim/rotate_spin.xml`
- Sets `fromDegrees="0"` to `toDegrees="360"` spinning around the exact center (`pivotX="50%"`, `pivotY="50%"`) in `1500ms`, repeating twice cleanly (`repeatMode="restart"`).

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

    <!-- Optional gentle fade-in paired inside <set> -->
    <alpha
        android:duration="800"
        android:fromAlpha="0.2"
        android:toAlpha="1.0" />
</set>
```

#### Step 2: Load & Execute via `AnimationUtils` in `TweenActivity.java`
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

        // Step 2a: Load XML animation from res/anim/
        Animation rotateAnim = AnimationUtils.loadAnimation(this, R.anim.rotate_spin);

        // Optional Step 2b: Listen for start/end lifecycle callbacks
        rotateAnim.setAnimationListener(new Animation.AnimationListener() {
            @Override public void onAnimationStart(Animation animation) {}
            @Override public void onAnimationRepeat(Animation animation) {}
            @Override public void onAnimationEnd(Animation animation) {
                Toast.makeText(TweenActivity.this, "Rotation Finished!", Toast.LENGTH_SHORT).show();
            }
        });

        // Step 2c: Trigger animation on the target View
        btnRotate.setOnClickListener(v -> ivLogo.startAnimation(rotateAnim));
    }
}
```

---

### 5. Advantages, Disadvantages & Applications

- **Advantages:**
  - **Minimal Memory Usage:** Animates a single existing drawable mathematically with almost zero extra RAM overhead.
  - **Reusable & Declarative:** One `res/anim/fade_in.xml` can be applied to buttons, logos, or cards across the whole app.
- **Disadvantages:**
  - **Visual Only (Original Hitbox Stays Behind):** After translating a clickable button with `<translate>`, user taps still register only at the button's *old* position (use `ObjectAnimator` when animating clickable positions).
  - Applies exclusively to `View` subclasses, not arbitrary non-UI data objects.
- **Applications:** Splash screen logos (Alpha/Scale), pull-to-refresh spinners (Rotate), slide-in toast banners (Translate), button press feedback.

---

### 6. Exam Memory Hook
- **4 Tween Types Mnemonic — "A-S-T-R":** **A**lpha (`opacity`), **S**cale (`size`), **T**ranslate (`move X/Y`), **R**otate (`spin degrees`).
- **Resource Directory:** Stored inside **`res/anim/`** (unlike Frame-by-Frame in `res/drawable/`).
- **2-Line Java Trigger:** `Animation anim = AnimationUtils.loadAnimation(this, R.anim.my_anim);` followed by `view.startAnimation(anim);`.
- **Center Pivot Value:** Always write `android:pivotX="50%"` and `android:pivotY="50%"` so `Scale` and `Rotate` stay centered on the View instead of anchoring at top-left `(0,0)`.
""",
        "examTip": "List all 4 tween types (**Alpha, Scale, Translate, Rotate**) stored in `res/anim/` and loaded via `AnimationUtils.loadAnimation()`.",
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
An **Android Notification** is a timely UI message displayed outside an app's normal screen—in the top **Status Bar**, **Notification Drawer**, **Lock Screen**, or as a floating **Heads-Up Banner**—to inform users about events, incoming messages, reminders, or progress without forcing the app open. Since Android 8.0 (API 26), every notification must belong to a registered **`NotificationChannel`**, and Android 13 (API 33) enforces the runtime permission `POST_NOTIFICATIONS`.

---

### 2. Detailed Explanation

#### Real-World Example: Food Delivery Order Alert (Zomato / Swiggy)
When an order transitions to **"Out for Delivery"**, the app displays a high-priority heads-up notification reading:
- **Small Icon & App Title:** Delivery bike icon + *"QuickBite Order Update"*
- **Content Title & Body:** *"Your Order #QB-408 is arriving in 10 mins!"*
- **Tap Action (`PendingIntent`):** Tapping the notification opens `OrderTrackingActivity` directly showing live rider GPS coordinates, and automatically clears the alert (`setAutoCancel(true)`).

#### Commonly Used Classes & Methods to Create Notifications
1. **`NotificationChannel` (Required for Android 8.0 / API 26+):**
   - Groups notifications into user-controllable categories (e.g., *"Order Updates"* vs. *"Promotions"*) where users can toggle sound, vibration, or importance.
   - **Key Methods / Constructor:** `new NotificationChannel(channelId, name, NotificationManager.IMPORTANCE_HIGH)`, `setDescription(...)`, `enableVibration(true)`.
   - Registered via `notificationManager.createNotificationChannel(channel)`.
2. **`NotificationCompat.Builder` (`androidx.core.app.NotificationCompat.Builder`):**
   - Builder pattern ensuring backward compatibility across OS versions while configuring appearance and behavior:
     - `setSmallIcon(R.drawable.ic_notif)` *(Mandatory monochrome silhouette icon)*
     - `setContentTitle("...")` and `setContentText("...")`
     - `setPriority(NotificationCompat.PRIORITY_HIGH)` *(Supports pre-API 26 heads-up behavior)*
     - `setContentIntent(pendingIntent)` *(Attaches tap destination)*
     - `setAutoCancel(true)` *(Dismisses alert automatically once tapped)*
     - `setStyle(new NotificationCompat.BigTextStyle().bigText(...))` *(Expandable multi-line text)*
3. **`PendingIntent` (`android.app.PendingIntent`):**
   - Wraps an explicit `Intent` giving the Android System Notification Manager permission to launch an Activity on behalf of your app later—even if your app process was closed.
   - **Factory Method:** `PendingIntent.getActivity(context, reqCode, intent, PendingIntent.FLAG_IMMUTABLE | PendingIntent.FLAG_UPDATE_CURRENT)`.
4. **`NotificationManager` / `NotificationManagerCompat`:**
   - System service responsible for issuing, updating, and removing alerts:
     - `notify(int notificationId, Notification n)`: Posts a new alert (or updates an existing alert sharing the same integer ID).
     - `cancel(int notificationId)` / `cancelAll()`: Removes posted notifications programmatically.

---

### 3. Visual / Structured Element

#### Android Notification Pipeline
```text
[Step 1: Register Channel (API 26+)]
NotificationChannel ("order_channel", IMPORTANCE_HIGH) ---> NotificationManager.createNotificationChannel()
                                                                         |
[Step 2: Wrap Tap Action]                                                v
Intent(OrderTrackingActivity) ---> PendingIntent.getActivity(..., FLAG_IMMUTABLE)
                                                                         |
[Step 3: Build & Dispatch]                                               v
NotificationCompat.Builder(ctx, "order_channel") ---> .build() ---> NotificationManagerCompat.notify(id, n)
```

#### Summary of Core Notification Classes & Methods
| Class | Key Methods | Essential Role |
| :--- | :--- | :--- |
| **`NotificationChannel`** | `setDescription()`, `enableVibration()` | Categorizes alerts & enforces importance on API 26+ |
| **`NotificationCompat.Builder`** | `setSmallIcon()`, `setContentTitle()`, `setContentText()`, `setContentIntent()`, `setAutoCancel()` | Constructs backward-compatible notification UI |
| **`PendingIntent`** | `getActivity()`, `FLAG_IMMUTABLE` | Safe deferred launch token when user taps notification |
| **`NotificationManagerCompat`** | `createNotificationChannel()`, `notify(id, n)`, `cancel(id)` | Publishes or updates alert in the Status Bar / Drawer |

---

### 4. Step-by-Step Worked Example (`OrderNotificationHelper.java`)

**Step 1:** Declare `POST_NOTIFICATIONS` permission in `AndroidManifest.xml` (required on Android 13+ / API 33):
```xml
<uses-permission android:name="android.permission.POST_NOTIFICATIONS" />
```

**Step 2:** Create Notification Channel and Show Order Delivery Alert in Java:
```java
package com.example.quickbite;

import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.os.Build;
import androidx.core.app.NotificationCompat;

public class OrderNotificationHelper {

    public static final String CHANNEL_ID = "order_updates_channel";
    private static final int NOTIFICATION_ID = 1001;

    public static void showOrderOutForDelivery(Context context, String orderCode) {
        NotificationManager manager =
                (NotificationManager) context.getSystemService(Context.NOTIFICATION_SERVICE);

        // 1. Create NotificationChannel on Android 8.0+ (API 26+)
        if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
            NotificationChannel channel = new NotificationChannel(
                    CHANNEL_ID,
                    "Order Tracking Updates",
                    NotificationManager.IMPORTANCE_HIGH
            );
            channel.setDescription("Live alerts for rider pickup and delivery arrival");
            manager.createNotificationChannel(channel);
        }

        // 2. Create PendingIntent so tapping opens OrderTrackingActivity
        Intent trackIntent = new Intent(context, OrderTrackingActivity.class);
        trackIntent.putExtra("order_id", orderCode);
        PendingIntent pendingIntent = PendingIntent.getActivity(
                context,
                0,
                trackIntent,
                PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE
        );

        // 3. Build Notification UI using NotificationCompat.Builder
        NotificationCompat.Builder builder = new NotificationCompat.Builder(context, CHANNEL_ID)
                .setSmallIcon(android.R.drawable.ic_dialog_info)
                .setContentTitle("Order " + orderCode + " Out for Delivery!")
                .setContentText("Your rider is 5 minutes away from your location.")
                .setPriority(NotificationCompat.PRIORITY_HIGH)
                .setContentIntent(pendingIntent)
                .setAutoCancel(true);

        // 4. Dispatch Notification
        manager.notify(NOTIFICATION_ID, builder.build());
    }
}
```

---

### 5. Advantages, Disadvantages & Applications

- **Advantages:**
  - **High Re-engagement:** Keeps users informed of critical real-time deliveries, OTPs, and reminders without keeping the app open.
  - **User Control via Channels:** Users can mute promotional noise while keeping urgent transaction alerts active.
- **Disadvantages:**
  - **Notification Fatigue / Uninstallation:** Excessive promotional push alerts prompt users to revoke notification permissions or uninstall the app.
- **Applications:** E-commerce & food delivery tracking, WhatsApp/Email chat alerts, Calendar meeting reminders, Foreground Media Player controls, Banking OTP/Debit alerts.

---

### 6. Exam Memory Hook
- **4 Mandatory Classes:** `NotificationChannel` (API 26+) -> `PendingIntent` (`FLAG_IMMUTABLE`) -> `NotificationCompat.Builder` -> `NotificationManager.notify()`.
- **Mandatory Small Icon:** Every notification *crashes* if `setSmallIcon(...)` is omitted!
- **Channel ID Match:** The string ID passed to `new NotificationChannel(ID, ...)` and `new NotificationCompat.Builder(ctx, ID)` must match identically.
- **Permission Note:** Android 13 (API 33) requires declaring `<uses-permission android:name="android.permission.POST_NOTIFICATIONS" />` and requesting it at runtime.
""",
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
Android runs across an extraordinarily diverse ecosystem of phones, foldables, tablets, and TVs spanning hundreds of physical sizes and pixel densities. Designing **density-independent layouts** using responsive units (`dp`, `sp`), size-qualified layout folders (`layout-sw600dp`), and **advanced drawable resources** (Vector Drawables, Nine-Patch, Shape, State List) ensures crisp visuals, zero clipping, proportional ergonomics, and seamless user experience across every device.

---

### 2. Detailed Explanation

#### Part A: Supporting Different Screen Sizes & Densities
1. **Screen Size Buckets & Smallest-Width Qualifiers:**
   - Devices span `small`, `normal`, `large`, and `xlarge` screens. Providing alternative layout folders like `res/layout-sw600dp/` (for 7–10" tablets) or `res/layout-land/` (for landscape orientation) lets apps switch cleanly from a 1-column phone UI to a **2-pane Master–Detail tablet UI**, maximizing screen productivity without tiny stretched text.
2. **Density-Independent Units (`dp` & `sp`) Instead of Raw `px`:**
   - High-density OLED displays pack 3x–4x more physical pixels per inch than budget screens. Writing dimensions in pixels (`px`) makes a button look huge on low-DPI screens and microscopic on flagship phones.
   - Using **`dp` (Density-independent Pixels)** keeps physical button dimensions (~`48dp` touch target) identical across screens via $px = dp \times (\frac{dpi}{160})$.
   - Using **`sp` (Scale-independent Pixels)** respects both screen density and the user's system Font Size accessibility setting.
3. **Density-Qualified Asset Buckets:**
   - Supplying tailored raster assets inside `drawable-mdpi`, `drawable-hdpi`, `drawable-xhdpi`, `drawable-xxhdpi`, and `drawable-xxxhdpi` prevents blurry upscaling or wasted memory from oversized bitmaps.

#### Part B: How Advanced Drawable Resources Improve User Experience
1. **Vector Drawables (`<vector>` XML):** Resolution-independent SVG-like graphics defined mathematically with paths; scale razor-sharp from `ldpi` watches to `xxxhdpi` tablets from a single tiny XML file, reducing APK size.
2. **Nine-Patch Images (`.9.png`):** Special stretchable PNG bitmaps with 1px black border guides defining *exact stretchable regions* vs. *safe text padding boxes*—keeping speech bubbles or button corners crisp at any width without corner distortion.
3. **Shape Drawables (`<shape>`):** Pure XML definitions for rounded rectangles, circles, borders (`<stroke>`), and color gradients without needing heavy PNG backgrounds.
4. **State List Drawables (`<selector>`):** Automatically switches widget appearance between `state_pressed="true"`, `state_focused="true"`, `state_enabled="false"`, and default states—giving users immediate tactile visual feedback.
5. **Layer List / Ripple / Inset Drawables:** Stack overlapping icons, shadows, or Material touch ripples cleanly in XML.

---

### 3. Visual / Structured Element

#### Android Screen Density Buckets (`1dp` Scaling Reference)
| Density Qualifier | Approximate DPI | Scaling Ratio (`px` per `1dp`) | Typical Device Example |
| :--- | :--- | :--- | :--- |
| **`ldpi`** | ~120 dpi | `0.75x` | Legacy low-res wearables / mini screens |
| **`mdpi` *(Baseline)*** | ~160 dpi | **`1.0x`** (`1dp = 1px`) | Standard baseline reference tablet/screen |
| **`hdpi`** | ~240 dpi | `1.5x` | Budget entry smartphones |
| **`xhdpi`** | ~320 dpi | `2.0x` | 720p HD smartphones |
| **`xxhdpi`** | ~480 dpi | `3.0x` | 1080p Full-HD flagship phones |
| **`xxxhdpi`** | ~640 dpi | `4.0x` | 1440p+ / 4K ultra-sharp flagships |

#### UX Impact Mapping
```text
Multi-Density Support (dp, sp, layout-sw600dp)  ---> Prevents tiny unreadable text & clipped buttons
        +
Vector Drawables + .9.png + <selector> <shape>  ---> Delivers razor-sharp icons, tactile press states & fast load
        =
Cohesive, High-Trust, Accessibility-Ready User Experience (UX)
```

---

### 4. Step-by-Step Worked Example (`<selector>` + `<shape>` + Vector Drawable)

#### Example 1: Responsive Tactile Button Background (`res/drawable/btn_primary_selector.xml`)
Combines a **State List (`<selector>`)** with **Shape Drawables (`<shape>`)** so the button visibly darkens when tapped and turns gray when disabled—with zero bitmap files needed:

```xml
<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">

    <!-- Pressed State -->
    <item android:state_pressed="true">
        <shape android:shape="rectangle">
            <solid android:color="#047857" />
            <corners android:radius="12dp" />
        </shape>
    </item>

    <!-- Disabled State -->
    <item android:state_enabled="false">
        <shape android:shape="rectangle">
            <solid android:color="#94A3B8" />
            <corners android:radius="12dp" />
        </shape>
    </item>

    <!-- Default Active State -->
    <item>
        <shape android:shape="rectangle">
            <gradient
                android:angle="0"
                android:endColor="#059669"
                android:startColor="#10B981" />
            <corners android:radius="12dp" />
            <padding android:bottom="12dp" android:left="20dp" android:right="20dp" android:top="12dp" />
        </shape>
    </item>
</selector>
```

#### Example 2: Resolution-Independent Icon (`res/drawable/ic_check_vector.xml`)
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

- **Advantages:**
  - **Zero Blurry Icons:** Vector Drawables eliminate pixelation on `xxxhdpi` screens while shrinking APK size by removing 5 PNG copies per icon.
  - **Accessible & Ergonomic UX:** Respecting `sp` ensures visually impaired users can enlarge font sizes cleanly without overlapping buttons (`48dp` minimum touch targets).
  - **Rich Interactive Polish:** XML `<selector>` and `<shape>` drawables eliminate static, unresponsive UI widgets.
- **Disadvantages:**
  - **Extra Testing Effort:** Designing multi-pane tablet layouts (`layout-sw600dp`) and custom `.9.png` stretch zones requires testing across emulator profiles.
- **Applications:** Messaging chat bubbles (`.9.png` stretchable containers), e-commerce responsive phone/tablet catalogs (`sw600dp`), dark-mode tactile buttons (`<selector>`).

---

### 6. Exam Memory Hook
- **Golden Formula:** $px = dp \times \frac{dpi}{160}$ (`mdpi` = 160 dpi baseline = 1:1).
- **`dp` vs `sp`:** Use **`dp`** for margins/heights/buttons (`>= 48dp` touch target); use **`sp`** exclusively for `textSize`.
- **Tablet & Orientation Qualifiers:** `res/layout-sw600dp/` (tablets >= 600dp wide) and `res/layout-land/` (landscape).
- **4 Advanced Drawables:** **Vector** (`<vector>`), **Nine-Patch** (`.9.png` stretchable borders), **Shape** (`<shape>` gradients/rounded corners), **State List** (`<selector>` press states).
""",
        "examTip": "Cover **`dp` vs `sp`**, **resource qualifiers (`layout-sw600dp`, `drawable-xxhdpi`)**, **Vector Drawables**, and **Nine-Patch (`.9.png`) + `<selector>` state lists**.",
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
Capturing photos inside an Android application can be implemented in two standard ways: either by delegating to the device's built-in Camera app via an **Implicit Camera Intent (`MediaStore.ACTION_IMAGE_CAPTURE`)**—ideal for profile photos, KYC documents, and quick snaps—or by embedding a custom live viewfinder directly inside the app using Jetpack **`CameraX`** or **`Camera2`** APIs.

---

### 2. Detailed Explanation

#### Approach 1: Implicit Camera Intent (`MediaStore.ACTION_IMAGE_CAPTURE`) — Recommended for Standard Capture
- **How It Works:** Rather than building exposure controls, flash logic, and sensor rotation code from scratch, the app launches the OS Camera app via an explicit contract (`ActivityResultContracts.TakePicture` or `TakePicturePreview`) and receives the captured image back asynchronously.
- **Thumbnail vs. Full-Resolution Storage:**
  - **`TakePicturePreview`:** Returns a small in-memory `Bitmap` thumbnail directly—zero storage permission or `FileProvider` setup needed.
  - **`TakePicture` + `FileProvider`:** Saves a crisp **full-resolution JPEG** into a pre-allocated app file URI exposed safely via `<provider>` (`androidx.core.content.FileProvider`), avoiding `FileUriExposedException` on Android 7.0+.
- **Modern Callback API:** `registerForActivityResult(ActivityResultContracts.TakePicture(), ...)` replaces the deprecated `startActivityForResult()` + `onActivityResult()` pattern cleanly.

#### Approach 2: Direct Custom Camera APIs (`Camera2` & Jetpack `CameraX`)
- **`Camera2` (`android.hardware.camera2`):** Low-level hardware pipeline giving granular control over manual ISO, shutter speed, RAW capture, and burst frame bursts—ideal for pro photography apps.
- **Jetpack `CameraX`:** Modern wrapper built atop `Camera2` offering lifecycle-aware preview (`Preview`), high-res photo capture (`ImageCapture`), and real-time barcode/ML frame inspection (`ImageAnalysis`) with minimal boilerplate.

---

### 3. Visual / Structured Element

#### Comparison of Android Image Capture Options
| Method | Best Use Case | Permissions Required | Implementation Complexity |
| :--- | :--- | :--- | :--- |
| **Camera Intent (`ACTION_IMAGE_CAPTURE`)** | Profile avatar upload, receipt scan, quick snap | Usually none (`CAMERA` optional unless declared) | **Low** (Uses system Camera app) |
| **Jetpack `CameraX`** | Custom filters, in-app QR scanner, social camera UI | `CAMERA` runtime permission mandatory | **Medium** (Lifecycle-bound PreviewView) |
| **`Camera2` API** | Pro manual DSLR mode, RAW capture, high-FPS bursts | `CAMERA` runtime permission mandatory | **High** (Session callbacks & surfaces) |

#### Camera Intent Capture Sequence
```text
[1. User Taps "Capture"] ---> [2. App prepares FileProvider URI]
                                         |
                                         v
[3. ActivityResultLauncher launches MediaStore.ACTION_IMAGE_CAPTURE]
                                         |
                                         v
[4. System Camera App Opens -> User Captures & Confirms Photo]
                                         |
                                         v
[5. Callback fires with result -> ImageView renders captured photo]
```

---

### 4. Step-by-Step Worked Example (Modern `ActivityResultLauncher` Camera Intent)

#### Step 1: Declare Optional Camera Hardware Feature in `AndroidManifest.xml`
```xml
<!-- required="false" ensures non-camera tablets can still install from Play Store -->
<uses-feature android:name="android.hardware.camera" android:required="false" />
```
*(If calling direct `CameraX`/`Camera2` or declaring `<uses-permission android:name="android.permission.CAMERA"/>`, request `Manifest.permission.CAMERA` at runtime before launching.)*

#### Step 2: Implement Camera Capture & Thumbnail Display in `CameraActivity.java`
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

    // 1. Register modern ActivityResultLauncher for camera bitmap capture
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

        // 2. Launch system Camera app safely when clicked
        btnCapture.setOnClickListener(v -> cameraLauncher.launch(null));
    }
}
```
*(For full-resolution capture, generate a temporary JPEG in `getExternalFilesDir(Environment.DIRECTORY_PICTURES)`, convert it via `FileProvider.getUriForFile(...)`, and pass that `Uri` into `ActivityResultContracts.TakePicture()`.)*

---

### 5. Advantages, Disadvantages & Applications

- **Advantages (Camera Intent):**
  - **Instant Reliability:** Leverages the OEM's optimized HDR, autofocus, and night-mode camera app immediately with ~20 lines of code.
  - **Privacy Friendly:** If `CAMERA` permission isn't declared in Manifest, Android handles privacy cleanly via user confirmation inside the system Camera UI.
- **Disadvantages:**
  - **App Switch Overhead:** Temporarily backgrounds your Activity, requiring state preservation if memory is tight; cannot place custom watermark buttons over the live preview.
- **Applications:** Social media profile updates, fintech KYC selfie/ID capture, expense receipt scanning, QR/barcode scanner apps (`CameraX`).

---

### 6. Exam Memory Hook
- **Standard Intent Action:** **`MediaStore.ACTION_IMAGE_CAPTURE`**.
- **Modern Result API:** Use **`registerForActivityResult(new ActivityResultContracts.TakePicturePreview(), ...)`** (replaces deprecated `startActivityForResult`).
- **Full-Resolution URI Rule:** Always generate a `content://` URI via **`FileProvider`** when passing `MediaStore.EXTRA_OUTPUT` (Android 7+ blocks raw `file://` URIs).
- **Custom Viewfinder API:** Mention Jetpack **`CameraX`** / **`Camera2`** whenever custom overlays or live filters are needed.
""",
        "examTip": "Show `MediaStore.ACTION_IMAGE_CAPTURE` with `ActivityResultLauncher` (modern replacement for `startActivityForResult`), and briefly mention **Camera2 / CameraX** for custom camera UIs.",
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
Android provides rich multimedia playback frameworks (`android.media` and `android.widget`) to play local resources (`res/raw/`), device files, and network audio/video streams (MP3, AAC, OGG, MP4, WebM). For **audio playback**, developers primarily use **`MediaPlayer`**; for **on-screen video playback**, Android offers **`VideoView`** paired with **`MediaController`** (or Jetpack **Media3 ExoPlayer** for adaptive streaming like HLS/DASH).

---

### 2. Detailed Explanation

#### Part A: Audio Playback Using `MediaPlayer`
`android.media.MediaPlayer` is a state-machine engine handling audio decoding and playback from raw resources or URLs.
- **Core Methods:**
  1. `MediaPlayer.create(context, R.raw.song)` — Convenience factory creating and synchronously preparing a local raw audio file.
  2. `setDataSource(url)` + `prepareAsync()` — Loads remote HTTP streams asynchronously (requires `OnPreparedListener` so UI doesn't freeze).
  3. `start()`, `pause()`, `stop()`, `seekTo(ms)`, `setLooping(true)` — Standard transport controls.
  4. `release()` — **Critical cleanup method** called in `onStop()` / `onDestroy()` to free hardware audio decoders immediately.

#### Part B: Video Playback Using `VideoView` & `MediaController`
- **`VideoView` (`android.widget.VideoView`):** Self-contained UI widget wrapping a `SurfaceView` and internal `MediaPlayer` to render video frames directly in XML layouts.
  - Key Methods: `setVideoURI(Uri)`, `setVideoPath(String)`, `setMediaController(MediaController)`, `start()`, `pause()`, `stopPlayback()`.
- **`MediaController` (`android.widget.MediaController`):** Plug-and-play floating transport bar supplying Play, Pause, Rewind, Fast-Forward, and a draggable seek timeline synchronized automatically to the `VideoView`.
- **Modern Enterprise Choice (`Media3 / ExoPlayer`):** Supports DRM, adaptive bitrate HLS/DASH, playlists, and seamless background audio Continuity beyond basic `VideoView`.

---

### 3. Visual / Structured Element

#### `MediaPlayer` State Machine Flow
```text
[Idle] --(setDataSource)--> [Initialized] --(prepare/prepareAsync)--> [Prepared]
                                                                          |
                                                                      start()
                                                                          v
[Released] <--(release)-- [Stopped] <--(stop)-- [Paused] <--(pause)-- [Started]
```

#### Audio vs. Video Playback APIs Comparison
| Feature | `MediaPlayer` (Audio) | `VideoView` + `MediaController` (Video) | Jetpack Media3 `ExoPlayer` |
| :--- | :--- | :--- | :--- |
| **Primary Target** | Background music, sound effects, podcasts | Simple embedded local/MP4 clips | Production streaming (YouTube/Netflix style) |
| **Built-in Scrubber UI?** | No (Build custom buttons) | Yes (`MediaController` bar) | Yes (`PlayerView` customizable UI) |
| **Resource Cleanup** | `mediaPlayer.release()` mandatory | `videoView.stopPlayback()` | `exoPlayer.release()` |
| **Streaming Formats** | Local MP3/OGG, basic HTTP | Local MP4/3GP, basic HTTP | HLS, DASH, SmoothStreaming, DRM |

---

### 4. Step-by-Step Worked Examples

#### Example A: Audio Playback Controller (`AudioPlayerActivity.java`)
Place `sample_audio.mp3` inside `res/raw/`.
```java
package com.example.mediademo;

import android.media.MediaPlayer;
import android.os.Bundle;
import android.widget.Button;
import androidx.appcompat.app.AppCompatActivity;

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
            if (mediaPlayer != null && !mediaPlayer.isPlaying()) {
                mediaPlayer.start();
            }
        });

        btnPause.setOnClickListener(v -> {
            if (mediaPlayer != null && mediaPlayer.isPlaying()) {
                mediaPlayer.pause();
            }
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
            mediaPlayer.release(); // Free hardware decoder cleanly
            mediaPlayer = null;
        }
    }
}
```

#### Example B: Video Playback (`activity_video.xml` + `VideoPlayerActivity.java`)
```xml
<!-- res/layout/activity_video.xml -->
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

- **Advantages:**
  - **Built into Core OS:** Zero external library dependencies needed for playing local MP3/MP4 media.
  - **Instant UI Controls:** `MediaController` attaches Play/Pause/Seek scrubbers to `VideoView` in 3 lines of code.
- **Disadvantages:**
  - **State Sensitivity:** Calling `MediaPlayer.start()` out of sequence (before `Prepared`) throws `IllegalStateException`.
  - `VideoView` lacks adaptive streaming bitrate switching and subtitle customization compared to `ExoPlayer`.
- **Applications:** E-learning lecture players, Meditation soundscapes, Music players (`MediaPlayer` inside a Foreground `Service`), In-app product demo tutorials.

---

### 6. Exam Memory Hook
- **Audio Engine:** `MediaPlayer.create(ctx, R.raw.clip)` -> `start()` -> `pause()` -> `stop()` -> **`release()`** (in `onStop()`).
- **Video Pair:** **`VideoView`** + **`MediaController`** (`setAnchorView()`, `setMediaController()`, `setVideoURI()`).
- **Raw URI Format:** `"android.resource://" + getPackageName() + "/" + R.raw.filename`.
- **Streaming Note:** Use `prepareAsync()` + `INTERNET` permission when playing remote MP3/MP4 URLs so the main thread doesn't freeze.
""",
        "examTip": "Cover both **`MediaPlayer`** (for audio: `create`, `start`, `pause`, `release`) and **`VideoView` + `MediaController`** (for video).",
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
**App Monetization** is the strategic process of generating sustainable revenue from an Android application after development and Play Store deployment—recovering engineering costs and funding continuous updates while carefully preserving user satisfaction. Choosing the wrong model (such as overly aggressive ads or upfront paywalls) triggers uninstalls, making alignment between **app category** and **monetization model** essential.

---

### 2. Detailed Explanation

#### Evaluation of Major Android App Monetization Strategies
1. **Paid Apps (Upfront Purchase):**
   - Users pay a one-time download fee upfront (e.g., *Tasker*, *Nova Launcher Prime*).
   - **Pros:** Immediate per-install revenue, clean ad-free experience. **Cons:** Severe barrier to entry since >90% of Play Store users expect free downloads.
2. **In-App Advertising (IAA via Google AdMob):**
   - App is free; revenue comes from impressions and clicks across four formats: **Banner** (bottom strips), **Interstitial** (full-screen between transitions), **Native** (blended feed cards), and **Rewarded Video Ads** (voluntary opt-in).
   - **Pros:** Scales effortlessly with large free traffic; Rewarded Ads boost retention. **Cons:** Excessive banner/interstitial ads irritate users; revenue depends on geography (CPM rates) and fails offline/with ad blockers.
3. **In-App Purchases (IAP via Google Play Billing):**
   - Free download offering digital items inside the app: **Consumables** (coins, gems, energy), **Non-Consumables** (remove ads, pro tool unlock), and **Season Passes**.
   - **Pros:** Uncapped high revenue ceiling from loyal "whale" buyers. **Cons:** Careful in-game economy balancing required to avoid "pay-to-win" backlash.
4. **Freemium & Subscriptions:**
   - Core features are free; recurring weekly/monthly/yearly fees unlock premium tiers or ad-free cloud services (e.g., *Spotify*, *Dropbox*, *Netflix*).
   - **Pros:** Predictable Recurring Revenue (MRR) and strong user retention. **Cons:** Free-to-paid conversion rates are typically low (~2–5%) and demand constant new content.
5. **Sponsorship & Affiliate Marketing:**
   - Partnering with brands for co-branded content or referral commissions (e.g., price-comparison apps linking to Amazon/Flipkart).

#### Best Recommended Strategy for a Gaming App
- **Recommendation: Hybrid Freemium Model (In-App Purchases + Rewarded Video Ads)**
- **Justification (Aligned with Top-Grossing Games like *Subway Surfers*, *Free Fire*, *Candy Crush*):**
  1. **Zero Friction Acquisition:** Making the base game **free** removes download hesitation and maximizes the multiplayer player pool.
  2. **Monetizing Non-Paying Players Without Annoyance:** Using **Rewarded Video Ads** (*"Watch a 30s ad to revive or earn 2x coins"*) turns free players into revenue generators willingly—players perceive ads as a helpful boost rather than spam.
  3. **High-Margin Revenue from Engaged Gamers:** Selling **Consumable IAPs** (gems, cosmetic skins, battle passes) and a **"Remove Forced Ads" Non-Consumable** maximizes lifetime value (LTV) from top spenders while keeping gameplay fair.

---

### 3. Visual / Structured Element

#### Comprehensive Monetization Comparison Matrix
| Strategy | Revenue Trigger | Pros | Cons | Best App Category |
| :--- | :--- | :--- | :--- | :--- |
| **Paid Apps** | Upfront download fee | Immediate revenue; 100% ad-free | Tiny audience; high marketing hurdle | Specialized utilities (*Tasker*, pro editors) |
| **In-App Ads (AdMob)** | Views / clicks / rewarded views | Huge user volume; works offline-lite | Irritating if intrusive; ad-blocker risk | Casual tools, hyper-casual games (*Truecaller*) |
| **In-App Purchases (IAP)** | Buying virtual coins, skins, unlocks | Unlimited revenue ceiling per user | Pay-to-win backlash risk if unbalanced | **Mid-core/hardcore mobile games** (*PUBG*) |
| **Freemium + Subscriptions** | Recurring monthly/annual billing | Predictable cash flow; high LTV | Requires constant content; high churn risk | OTT streaming, Cloud, Fitness (*Spotify*, *Netflix*) |
| **Affiliate / Sponsorship** | Brand deals & referral clicks | Non-intrusive user experience | Relies on external brands & conversions | E-commerce deal apps, niche fitness/news |

---

### 4. Step-by-Step Worked Example (Hybrid Gaming App Funnel Design)

How a mobile Endless-Runner Game applies the **Hybrid Freemium + Rewarded Ads** strategy:
1. **Free Entry & Onboarding:** User installs free from Google Play; core 10-level gameplay runs completely distraction-free to build engagement before monetizing (*Value first, monetize later*).
2. **Rewarded Video Integration (AdMob):** When the player crashes mid-run, show an optional prompt: *"Watch short video for 1 Free Revive!"* -> high opt-in eCPM with positive UX.
3. **Consumable & Non-Consumable IAPs (Play Billing):** Offer ₹79 *"Starter Coin Pack"*, cosmetic character outfits (non-pay-to-win), and a ₹199 *"Remove Interstitial Ads Forever"* pack.
4. **Analytics & A/B Tuning (Firebase):** Track Day-7 retention and ARPDAU (Average Revenue Per Daily Active User) to fine-tune ad frequency and regional pricing (₹50–₹200 in India vs. $1–$5 globally).

---

### 5. Advantages, Disadvantages & Applications

- **Advantages (Hybrid Model):**
  - **Dual Revenue Capture:** Earns from 100% of active gamers (even non-spenders via Rewarded Ads) while capturing high margins from VIP IAP buyers.
  - **Higher Retention:** Non-forced rewarded videos keep players playing longer instead of rage-quitting due to pop-up banners.
- **Disadvantages:**
  - Google Play takes a service fee (15%–30%) on digital Play Billing IAPs/subscriptions.
  - Poorly balanced virtual economies can cause pay-to-win negative Play Store reviews.
- **Applications:** Mobile games (*Subway Surfers*, *Free Fire*), Fitness & Meditation apps (Freemium + IAP modules + Affiliate gear), Productivity suites (Freemium Subscriptions).

---

### 6. Exam Memory Hook
- **5 Core Models:** **Paid**, **In-App Ads**, **In-App Purchases (IAP)**, **Subscriptions**, **Freemium** (+ **Affiliate/Sponsorship**).
- **4 Ad Formats:** **Banner**, **Interstitial**, **Native**, **Rewarded Video** (highest gamer satisfaction).
- **3 IAP Types:** **Consumables** (coins/energy), **Non-Consumables** (remove ads), **Subscriptions** (VIP pass).
- **Gaming Verdict:** Always recommend **Hybrid Freemium (IAP + Rewarded Video Ads)**—free install for mass reach + voluntary ad revives + cosmetic/consumable IAPs.
""",
        "examTip": "Use a 4-strategy Pros/Cons table and explicitly recommend **Hybrid Freemium (IAP + Rewarded Video Ads)** for mobile gaming.",
    },
]
