"""Curated syllabus enhancements, groupings, and solutions for Software Engineering (MC03094021)."""

SUBJECT_META = {
    "slug": "se",
    "shortName": "SE",
    "accentColor": "#d97706",
    "unitOverrides": {
        1: {
            "title": "Introduction, Software Processes & Agile Development",
            "topics": [
                "Layered Software Engineering",
                "Waterfall & Prototyping Process Models",
                "Agile Methods & 12 Agile Principles",
            ],
        },
        2: {
            "title": "Requirements Engineering & System Modeling",
            "topics": [
                "Requirements Engineering Process (7 Tasks)",
                "Stories & Scenarios",
                "UML Use Case, Sequence & Activity Diagrams",
            ],
        },
        3: {
            "title": "Architectural Design, UML & Design Patterns",
            "topics": [
                "Architectural Design Decisions",
                "Architectural Styles & Pipe-and-Filter",
                "UML Class Diagrams",
                "Design Patterns",
            ],
        },
        4: {
            "title": "Software Testing & Reliability Engineering",
            "topics": [
                "Development, Release & User Testing",
                "Unit, Alpha & Beta Testing",
                "Availability vs. Reliability",
                "Fault-Tolerant Architectures",
            ],
        },
        5: {
            "title": "Project Management & Quality Management",
            "topics": [
                "Risk Identification & Management",
                "Motivating People & Teamwork",
                "Software Quality & Standards",
                "Formal Technical Reviews & Inspections",
            ],
        },
    },
}

QUESTIONS = [
    {
        "id": "se-01",
        "unitNumber": 4,
        "topics": ["Development, Release & User Testing", "Unit, Alpha & Beta Testing"],
        "coreRelevance": 13,
        "primaryQuestion": "What is Software Testing? Explain its types and compare Development Testing (including Unit Testing), Release Testing, and User Testing in terms of objectives and scope.",
        "sources": [
            ("Winter 2025", "Q.2 (a)"),
            ("Summer 2026", "Q.4 (a)"),
            ("Summer 2026", "Q.4 OR (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Software Testing** means running a program with test inputs to check two key things: **(1) Validation Testing**—proving the software actually does what the customer wants (*"building the right product"*), and **(2) Defect Testing**—finding bugs, wrong answers, and crashes before users touch it (*"building the product right"*).

---

### 2. Detailed Explanation: 3 Main Stages of Testing (Sommerville)

1. **Development Testing (Bug Hunt by Developers):**
   - Done by the programmers writing the code across three growing steps:
     - **Unit Testing:** Tests **one single function, method, or class alone** (isolated using fake test inputs/mocks). For a class, you test all methods, check all attributes, and test every state change (like *WeatherStation*: `Shutdown -> Running -> Testing -> Transmitting`).
     - **Component Testing:** Joins several units together and tests the **connections/interfaces** between them.
     - **System Testing:** Puts the whole app together and checks how all modules work together (including speed and reliability using Use Cases & Sequence Diagrams).
2. **Release Testing (Independent Check by QA Team):**
   - Done by a **separate QA testing team** (who did not write the code) on a candidate release before shipping.
   - Always **Black-Box Testing** (testing from outside rules/SRS without peeking inside code):
     - **Requirements-Based Testing:** Tests every single SRS requirement rule one by one.
     - **Scenario Testing:** Acts out real user stories (like nurse *Kate* downloading patient records offline in MHC-PMS) across the app.
     - **Performance & Stress Testing:** Pushes heavy user load slowly upward until seeing how the app handles pressure.
3. **User Testing (Real Customer Check):**
   - Even if lab tests pass 100%, real office networks, messy user data, and real habits always expose new issues! Splits into:
     - **Alpha Testing:** Invited users test the software **at the developer's office** while engineers watch.
     - **Beta Testing:** Users download a near-final release and test it freely **at their own home/office**.
     - **Acceptance Testing:** Customer tests a custom system in 6 steps (**Criteria -> Plan -> Write Tests -> Run -> Negotiate Fixes -> Accept/Reject**) to formally buy off on it.

#### How Automated Unit Testing Works (`JUnit` / `PyTest`) + TDD
- Every automated unit test follows 3 clean steps: **Setup** (create inputs) -> **Call** (run method) -> **Assertion** (`assertEquals(expected, actual)`).
- Test both **Normal inputs** and **Weird/Boundary inputs** (empty arrays, negative numbers). In **TDD (Test-Driven Development)**, programmers write the test *first*, watch it fail, write simple code to pass it, then clean up code.

---

### 3. Comparison Table: Development vs. Release vs. User Testing

| Feature | 1. Development Testing | 2. Release Testing | 3. User Testing |
|---|---|---|---|
| **Who Runs It** | Software developers | Separate QA / Testing team | Actual customers / end-users |
| **Main Goal** | **Find code bugs early** (Defect Testing) | **Prove release is ready to ship** (Validation Testing) | **Check real-world usability & fit** |
| **Scope & Levels** | **Unit** -> **Component** -> **System** testing | **Black-box**: Requirements, Scenarios, Performance/Stress | **Alpha**, **Beta**, and **Acceptance** testing |
| **Sees Source Code?** | Yes (White-box & Grey-box) | No (Black-box — tests from SRS specs) | No (Black-box — real everyday use) |

---

### 4. Step-by-Step Worked Example (Patient Management System `MHC-PMS`)

1. **Unit Test Example (JUnit 5):**
   ```java
   @Test
   void warnsWhenPrescribingAllergicDrug() {
       // 1. Setup: Patient allergic to Penicillin
       Patient p = new Patient("P101", List.of("Penicillin"));
       PrescriptionService service = new PrescriptionService();

       // 2. Call & 3. Assertion: Must trigger warning!
       PrescriptionResult res = service.prescribe(p, "Penicillin");
       assertTrue(res.hasAllergyWarning());
   }
   ```
2. **Release Test:** QA team runs nurse *Kate's* full home-visit scenario under busy network load.
3. **User Acceptance:** Hospital doctors test it inside a real clinic across all 6 acceptance stages before signing off.

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Catching bugs in Unit Testing costs 10x–100x less than fixing crashes after launch; separate Release Testing stops developer blind spots.
- **Disadvantages:** Testing only proves bugs *exist* when found—it can never prove 0 bugs exist (pair with static **Inspections**!).
- **Applications:** Automated JUnit pipelines in Agile, hospital/banking release gates, mobile app open Beta programs.

---

### 6. Exam Memory Hook
- **3 Testing Stages:** **Development** (Devs: Unit/Component/System) -> **Release** (Separate QA: Black-box) -> **User** (Users: Alpha/Beta/Acceptance).
- **Unit Test 3 Parts:** **Setup -> Call -> Assertion**.
- **Alpha vs Beta:** **Alpha** = Developer site; **Beta** = User's own real site!""",
        "examTip": "Draw the 3-column comparison table (**Development vs Release vs User Testing**) and break Development Testing clearly into **Unit -> Component -> System**.",
    },
    {
        "id": "se-02",
        "unitNumber": 1,
        "topics": ["Waterfall & Prototyping Process Models"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain the Waterfall Model and its phases, along with its advantages and disadvantages.",
        "sources": [
            ("Winter 2025", "Q.1 (a)"),
            ("Summer 2026", "Q.2 (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
The **Waterfall Model** (introduced by Winston Royce in 1970) is the classic **step-by-step, plan-driven software development model** where work flows straight downward through separate stages like water over stepped rocks. Each stage must finish cleanly and get signed off before the next stage starts.

---

### 2. Detailed Explanation: 5 Main Phases of the Waterfall Model (Sommerville)

1. **Phase 1 — Requirements Analysis & Definition:**
   - Talk to customers to understand every goal, rule, and feature, then freeze everything inside a signed **SRS (Software Requirements Specification)** document.
2. **Phase 2 — System & Software Design:**
   - Plan how the whole software will be built before coding—draw the system architecture, database tables, screens, and module blueprints (**SDD**).
3. **Phase 3 — Implementation & Unit Testing:**
   - Programmers write actual source code module by module and run **Unit Tests** on each piece to make sure it works alone.
4. **Phase 4 — Integration & System Testing:**
   - Join all modules together into the full app and run complete end-to-end tests against the original SRS requirements before handing it over.
5. **Phase 5 — Operation & Maintenance:**
   - Usually the **longest and costliest phase**: install software for users, fix hidden bugs discovered later, update it for new OS hardware, and add needed improvements.

#### When Does Waterfall Work Well?
- Works best for **big, strict, well-understood systems** (like airplane controls, government bridges, or fixed medical machines) where rules are crystal clear from Day 1 and **rarely change**!

---

### 3. Visual Waterfall Diagram & Phase Table

```text
+------------------------------------------+
| 1. Requirements Analysis & Definition    | ---> Output: Signed SRS Doc
+--------------------+---------------------+
        ^            | (Sign-off Gate)
        | Fix/Update v
+--------------------+---------------------+
| 2. System & Software Design              | ---> Output: Architecture & DB Plan
+--------------------+---------------------+
        ^            |
        |            v
+--------------------+---------------------+
| 3. Implementation & Unit Testing         | ---> Output: Coded & Tested Units
+--------------------+---------------------+
        ^            |
        |            v
+--------------------+---------------------+
| 4. Integration & System Testing          | ---> Output: Full Tested Software
+--------------------+---------------------+
        ^            |
        |            v
+--------------------+---------------------+
| 5. Operation & Maintenance               | ---> Output: Live App + Bug Fixes
+------------------------------------------+
```

| Phase | Main Work Done | Deliverable Output |
|---|---|---|
| **1. Requirements** | Gather user needs & lock features | **SRS** Document |
| **2. Design** | Plan modules, UI & DB schema | **SDD** Design Document |
| **3. Implementation** | Write code & test small units | Working Code Units + Unit Reports |
| **4. Testing** | Combine everything & test whole system | Final Tested Release |
| **5. Maintenance** | Deploy live, fix bugs & update | Live Patches & Upgrades |

---

### 4. Step-by-Step Worked Example (Metro Train Braking Software)
1. **Requirements:** Railway engineers lock exact safe braking speeds and emergency stop distances in a signed SRS.
2. **Design:** Architects plan dual-backup hardware sensors and braking controller logic.
3. **Implementation & Unit Testing:** Programmers code C/Ada modules and test each braking math function.
4. **System Testing:** Full train simulator runs 1,000+ emergency brake scenarios.
5. **Maintenance:** Deployed across city metro stations with regular safety inspections for years.

---

### 5. Advantages & Disadvantages
- **Advantages:** Very clear deadlines and checkpoints, clean full documentation, easy to manage large multi-city teams, and great for safety audits.
- **Disadvantages:** **Very hard to handle late changes** (changing 1 requirement means redoing earlier docs, designs, and code!), customers wait until the very end to see working software, and fails on fast-changing business apps!

---

### 6. Exam Memory Hook
- **5 Exact Phases:** **Requirements -> Design -> Implementation & Unit Test -> Integration & System Test -> Operation & Maintenance**.
- **Main Drawback:** **Rigid plan** — hates late requirement changes!
- **Best Use:** Frozen, clear, safety/government projects; **Bad Use:** Startups & fast-changing web apps.""",
        "examTip": "Draw the 5-step downward diagram and clearly stress its **plan-driven rigidity** (great for fixed rules, bad when customer changes mind).",
    },
    {
        "id": "se-03",
        "unitNumber": 1,
        "topics": ["Agile Methods & 12 Agile Principles"],
        "coreRelevance": 13,
        "primaryQuestion": "What are Agile methods? Write a note on Agile software development and explain the 12 Agile Principles.",
        "sources": [
            ("Winter 2025", "Q.4 (a)"),
            ("Summer 2026", "Q.1 (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Agile Software Development** (created in the 2001 **Agile Manifesto**) is a fast, flexible, step-by-step way to build software in short 1–4 week cycles (**Sprints**). Instead of wasting months writing giant rulebooks like Waterfall before writing any code, Agile works closely with customers every week, ships working features fast, and gladly welcomes changing needs!

---

### 2. Detailed Explanation

#### The 4 Core Values of the Agile Manifesto
1. **People and talking together** over strict rules and tools.
2. **Working software** over huge piles of paperwork.
3. **Working with the customer** over arguing over legal contracts.
4. **Adjusting to changes** over sticking stubbornly to an old plan.

#### The 12 Agile Principles (Grouped into 4 Easy Sets!)

**Set 1 — Customer Value & Changing Needs (Principles 1–4):**
1. **Make Customers Happy Early:** Keep shipping useful working software early and continuously.
2. **Welcome Changes Anytime:** Even late changes are welcome if they give the customer a business edge.
3. **Deliver Often:** Ship working updates every couple of weeks (shorter cycles are better!).
4. **Work Together Daily:** Business people and programmers must talk and collaborate every day.

**Set 2 — People & Open Talk (Principles 5–6):**
5. **Trust Motivated People:** Pick good people, give them tools and support, and trust them to get the work done.
6. **Talk Face-to-Face:** The fastest, clearest way to solve questions is talking directly face-to-face instead of long email chains.

**Set 3 — Clean Working Code & Steady Speed (Principles 7–10):**
7. **Measure Progress by Working Code:** Working software—not slide decks or %.done charts—shows real progress!
8. **Steady Healthy Pace:** Teams should keep a steady pace forever without exhausting weekend crunches.
9. **Focus on Clean Design:** Writing clean code and testing continuously makes future changes much easier.
10. **Keep It Simple:** Don't build complicated extra features nobody asked for yet—maximize work *not* needed!

**Set 4 — Self-Managing Teams & Improving (Principles 11–12):**
11. **Self-Organizing Teams:** Empowered small teams build the best designs on their own without micromanagers.
12. **Reflect & Improve Regularly:** After every sprint, pause (**Retrospective**) to discuss how the team can work even better next time!

---

### 3. Visual Sprint Loop & Agile vs. Waterfall Table

```text
[Prioritized To-Do List] ---> [Sprint Plan (2 Weeks)]
                                        |
                                        v
     +-------------------> [Daily 15-min Talk + Code + Test]
     |                                  |
     | Pick Improvements                v
[Retrospective] <--- [Demo Working App to Customer (Sprint Review)]
```

| Feature | Agile Development | Waterfall (Plan-Driven) |
|---|---|---|
| **Progress Check** | Live working app features | Signed documents & charts |
| **Customer Changes** | Welcomed anytime | Resisted; expensive to redo |
| **Customer Contact** | Talks daily / every 2 weeks | Talks mainly at Start & End |
| **Best Team Size** | Small / medium teams (< 12) | Huge distributed government teams |

---

### 4. Step-by-Step Practical Example (Online Bookstore App)
1. **Sprint 1 (Principles 1, 3, 7, 10):** Instead of planning 50 future screens on paper, the 6-person team builds just **Book Search + Cart + Checkout** cleanly in 14 days and shows a live working app to the client!
2. **Sprint 2 (Principles 2, 4):** Seeing the demo, the client asks for *"UPI QR Payment"*. Because Agile welcomes change, they simply swap out a lower-priority wishlist task from Sprint 2's list.
3. **Team Habits (Principles 6, 8, 9, 12):** Team holds quick daily 15-min standups, keeps automated tests clean without overtime burnout, and fixes slow code-review delays during their Sprint Retrospective!

---

### 5. Advantages & Challenges (Sommerville)
- **Advantages:** Users get helpful features months sooner, far less wasted code, happy motivated teams, and easy adaptation to market shifts.
- **Challenges:** Busy customers sometimes stop attending demos, huge multi-company teams struggle to coordinate without docs, and fixed-price contracts clash with changing scopes.

---

### 6. Exam Memory Hook
- **4 Values:** **People** > Rules; **Working App** > Docs; **Customer Help** > Contracts; **Adapting** > Old Plan.
- **12 Principles in 4 Groups:** **1–4** Customer & Change -> **5–6** Trust & Face-to-Face -> **7–10** Working Code, Healthy Pace, Clean Design, Simplicity -> **11–12** Self-Organizing & Retrospectives.
- **Principle 10 Catchphrase:** *"Simplicity—do only what is truly needed!"*""",
        "examTip": "Group the 12 principles cleanly into **Customer (1–4)**, **People (5–6, 11–12)**, and **Product/Engineering (7–10)** so you easily recall all 12 in the exam!",
    },
    {
        "id": "se-04",
        "unitNumber": 2,
        "topics": ["Requirements Engineering Process (7 Tasks)"],
        "coreRelevance": 13,
        "primaryQuestion": "What is Requirement Engineering? Explain the Requirement Engineering process and its 7 distinct tasks.",
        "sources": [
            ("Winter 2025", "Q.1 (b)"),
            ("Summer 2026", "Q.3 (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Requirements Engineering (RE)** is the structured step-by-step process of **finding out, analyzing, agreeing on, writing down, checking, and tracking** what a software system must do (**Functional Requirements**) and what rules/limits it must follow like speed and safety (**Non-Functional Requirements**). Doing RE carefully stops teams from building the wrong app!

---

### 2. Detailed Explanation: Pressman's 7 Distinct Tasks of RE

1. **Task 1 — Inception (Getting Started):**
   - Ask the basic opening questions: *Why are we building this? Who will use it? Is it even possible and worth the budget?* Identify stakeholders and open communication.
2. **Task 2 — Elicitation (Gathering User Needs):**
   - Collect real requirements through interviews, workshops, **User Stories / Scenarios**, **Use Cases**, and **Ethnography** (watching users work silently at their desks!).
3. **Task 3 — Elaboration (Refining into Clear Models):**
   - Take messy interview notes and turn them into clean visual models (**UML Use Case, Class, Sequence & Activity diagrams**) showing users, actions, data, and rules clearly.
4. **Task 4 — Negotiation (Settling Clashes):**
   - Users always ask for more features than budget or deadlines allow! Settle conflicts with friendly *"win–win"* trade-offs—ranking must-have features for Release 1 and moving extras to Release 2.
5. **Task 5 — Specification (Writing the Formal SRS):**
   - Write down all agreed features and constraints clearly inside a **Software Requirements Specification (SRS)** using clear simple English, tables, and UML diagrams for both clients and coders.
6. **Task 6 — Validation (Checking SRS Quality):**
   - Double-check the written SRS against **5 Sommerville checks**: **Validity** (is this what users really need?), **Consistency** (do two rules clash?), **Completeness** (anything missing?), **Realism** (can our budget/tech build it?), and **Verifiability** (can QA actually test it?).
7. **Task 7 — Requirements Management (Tracking Changes):**
   - Rules always evolve during a project! Keep version control, trace which code implements which requirement (**Traceability Matrix**), and calculate the cost before approving late changes.

---

### 3. Visual Pipeline & 7-Task Summary Table

```text
[1. Inception] ---> [2. Elicitation] ---> [3. Elaboration] ---> [4. Negotiation]
                                                                       |
                                                                       v
[7. Req. Management] <--- [6. Validation] <--- [5. Specification (SRS Document)]
 (Track late changes)     (5 SRS Checks!)      (Clear Contract + UML Diagrams)
```

| RE Task | Simple Question Asked | Key Output / Tool |
|---|---|---|
| **1. Inception** | *Why build this & who are the users?* | Project scope & Feasibility check |
| **2. Elicitation** | *What do users actually need?* | Interviews, Scenarios, Ethnography |
| **3. Elaboration** | *How do parts and users interact?* | UML Use Case, Class & Activity Diagrams |
| **4. Negotiation** | *What fits our time & money?* | Ranked priority list (`Release 1` vs `2`) |
| **5. Specification** | *What is our official blueprint?* | Formal **SRS Document** |
| **6. Validation** | *Is the SRS error-free & testable?* | Reviews against 5 SRS quality checks |
| **7. Management** | *How do we handle changing requests?* | Version tracking & Change Impact Log |

---

### 4. Step-by-Step Worked Example (Hospital Patient System — `MHC-PMS`)
1. **Inception & Elicitation:** Watching clinic nurses (`Ethnography`) reveals they visit homes offline without Wi-Fi—exposing a hidden requirement to encrypt records on laptops!
2. **Elaboration & Negotiation:** Directors want live video streaming (too costly right now), while nurses urgently need encrypted offline access. They agree on offline sync in Release 1 and video in Release 2.
3. **Specification & Validation:** Written into SRS (*"Warn doctor immediately if prescribed drug clashes with logged patient allergies"*), validated by writing clear pass/fail test cases.
4. **Management:** When privacy laws add audit logging mid-year, Traceability tracks exactly which DB tables must update.

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Fixes missing requirements early when changes cost peanuts instead of rewriting live software later; prevents budget scope blowups.
- **Disadvantages:** Spending too long polishing giant paper SRS docs before showing any prototype hurts fast-moving businesses.
- **Applications:** Hospital software (`MHC-PMS`), banking systems, government contracts, Agile Backlog grooming.

---

### 6. Exam Memory Hook
- **7 Tasks Acronym ("I-E-E-N-S-V-M"):** **I**nception -> **E**licitation -> **E**laboration -> **N**egotiation -> **S**pecification -> **V**alidation -> **M**anagement.
- **5 SRS Checks ("V-C-C-R-V"):** **V**alid, **C**onsistent, **C**omplete, **R**ealistic, **V**erifiable!""",
        "examTip": "List all **7 Pressman RE tasks** in order (**Inception, Elicitation, Elaboration, Negotiation, Specification, Validation, Management**) plus the **5 SRS checks**.",
    },
    {
        "id": "se-05",
        "unitNumber": 2,
        "topics": ["UML Use Case, Sequence & Activity Diagrams"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain UML Sequence Diagrams and draw/explain Sequence Diagrams for (a) Microwave Oven Process and (b) Hotel Management System.",
        "sources": [
            ("Winter 2025", "Q.3 (b)"),
            ("Summer 2026", "Q.2 OR (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
A **UML Sequence Diagram** is an easy-to-follow interaction diagram showing **who talks to whom, and in what exact step-by-step time order** for one task (use case). Objects and actors sit across the top, dotted vertical lines (**lifelines**) drop straight down showing time passing from top to bottom, and labeled arrows show method calls and replies passing back and forth!

---

### 2. Detailed Explanation: Main Symbols to Know
1. **Top Boxes (Actors & Objects):** Drawn side-by-side at the top (`:User`, `:ControlPanel`, `:DoorSensor`).
2. **Lifelines (`|` Dotted Vertical Lines):** Drop down underneath each object showing time passing downwards.
3. **Activation Bar:** Tall thin box drawn on a lifeline when that object is actively busy running a function.
4. **Messages & Replies:**
   - **Solid Arrow (`----->`):** Sends a request / calls a function (`isDoorClosed()`).
   - **Dashed Arrow (`< - - -`):** Sends an answer back (`true` or `receipt`).
5. **Conditional Frames (`alt` / `loop`):** Boxes showing *if/else* checks (`[doorClosed == true]`) or repeating loops!

#### How Both Exam Systems Work
- **(a) Microwave Oven:** User sets power & timer -> presses Start -> Oven checks **is door closed?** (`alt [isClosed]`). If closed, turns on Magnetron heater, counts timer down to `0`, shuts off, and beeps! If door is open, stays safe and tells User *"Close Door"*.
- **(b) Hotel Management System:** Guest searches available dates -> UI asks `RoomManager` -> DB returns free rooms -> Guest books room -> `PaymentGateway` confirms payment -> DB saves booking & locks room -> Guest receives booking slip!

---

### 3. Visual Sequence Diagrams

#### (a) Sequence Diagram: Microwave Oven Process
```text
 :User          :ControlPanel       :DoorSensor       :Magnetron/Timer
   |                  |                  |                   |
   |---selectPower()->|                  |                   |
   |---setTime(120)-->|                  |                   |
   |---pressStart()-->|                  |                   |
   |                  |--isDoorClosed()->|                   |
   |                  |<- - true - - - - |                   |
   |                  |                                      |
   |   [alt: doorClosed == true]                             |
   |                  |--startHeating(power, 120)----------->|
   |                  |                                 (Cook loop)
   |                  |                                 [tick-- to 0]
   |                  |<- - - timerExpired() - - - - - - - - |
   |                  |--stopHeating()---------------------->|
   |<- - beepSound()- |                                      |
   |   [else: doorOpen]                                      |
   |<- -"Close Door"- |                                      |
```

#### (b) Sequence Diagram: Hotel Management System (Room Booking)
```text
 :Guest           :BookingUI       :RoomManager       :PaymentGateway     :Database
   |                  |                 |                    |               |
   |--searchRoom()--->|                 |                    |               |
   |                  |--checkAvail()-->|                    |               |
   |                  |                 |--queryFreeRooms()----------------->|
   |                  |                 |<- - availableList - - - - - - - - -|
   |<- -showRooms()- -|<- -roomList- - -|                    |               |
   |                  |                 |                    |               |
   |--bookRoom()----->|--createOrder()->|                    |               |
   |                  |                 |--processPay(amt)-->|               |
   |                  |                 |<- - paySuccess() - |               |
   |                  |                 |--saveBooking() & updateStatus()--->|
   |                  |                 |<- - bookingId - - - - - - - - - - -|
   |<- -confirmSlip()-|<- -receipt- - - |                    |               |
```

---

### 4. Step-by-Step Walkthrough
- **Microwave Safety Check:** Before heating food, `:ControlPanel` *always* asks `:DoorSensor.isDoorClosed()`. Only if `true` does `:Magnetron/Timer` turn on for 120 seconds, then turn off and beep!
- **Hotel Payment Order:** Only *after* `:PaymentGateway` returns `paySuccess()` does `:RoomManager` lock the room in `:Database` and send a booking confirmation slip back to `:Guest`!

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Shows exact step-by-step call order clearly, spots missing safety checks (like open doors or failed card payments), and maps directly into code methods and QA test steps.
- **Disadvantages:** Gets wide and messy if too many objects sit on one page (draw 1 Sequence Diagram per single Use Case!).
- **Applications:** Documenting API calls, hardware controllers, login/checkout flows, and QA integration tests.

---

### 6. Exam Memory Hook
- **Reading Direction:** **Left <-> Right = Objects**, **Top -> Bottom = Time**!
- **Arrows:** Solid (`--->`) = Request; Dashed (`<- - -`) = Reply.
- **Microwave Trap:** Must include **`isDoorClosed()`** safety check inside `alt`!
- **Hotel Trap:** Lock room in DB **only after** `PaymentGateway` confirms payment!""",
        "examTip": "Draw vertical dashed lifelines, top-to-bottom time ordering, solid calls (`-->`), dashed returns (`<--`), and safety/payment checks (`isDoorClosed()`, `checkAvail()`).",
    },
    {
        "id": "se-06",
        "unitNumber": 3,
        "topics": ["UML Class Diagrams"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain UML Class Diagrams with all key components, and draw a Class Diagram for a Logistic Management System.",
        "sources": [
            ("Winter 2025", "Q.5 OR (a)"),
            ("Summer 2026", "Q.3 OR (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
A **UML Class Diagram** is the main **structural blueprint** in Object-Oriented software design (`Lecture 5` & `SE MODEL.pdf`). It shows every **Class** in the software (drawn as a 3-part rectangle with its name, data fields, and methods), access rules (**visibility**), count rules (**multiplicity**), and how classes connect to each other (**Association, Aggregation, Composition, Inheritance**).

---

### 2. Detailed Explanation: 4 Key Components of a Class Diagram

1. **The 3-Part Class Box:**
   - **Top Box:** Class Name (e.g., `Order`).
   - **Middle Box (Attributes):** Data variables (`- orderId: int`).
   - **Bottom Box (Methods):** Functions (`+ calculateFee(): float`).
2. **Visibility Symbols (`SE MODEL.pdf` Table 5-2):**
   - **`+` Public:** Any class can read/call it.
   - **`-` Private:** Locked inside this class only.
   - **`#` Protected:** Visible inside this class and its child subclasses.
   - **`~` Package:** Visible inside the same package folder.
3. **Multiplicity Numbers (`SE MODEL.pdf` Table 5-3):**
   - Placed at line ends to show counts: **`1`** (exactly one), **`0..1`** (optional 0 or 1), **`*` or `0..*`** (zero or many), **`1..*`** (at least one).
4. **4 Ways Classes Connect:**
   - **Association (`───`):** Normal link (*"Customer places Order"*).
   - **Aggregation (`◇──` Hollow Diamond):** Loose *"has-a"* group where parts live on even if the group closes (*"Warehouse stores Shipments"*).
   - **Composition (`◆──` Filled Diamond):** Tight *"owns-a"* bond where deleting the parent destroys the parts (*"Order owns Shipment"*).
   - **Inheritance / Generalization (`───▷` Hollow Arrow):** *"is-a"* parent–child reuse (*`Truck` and `CargoPlane` extend `Vehicle`*).

---

### 3. Quick Symbols Table & Logistic Management Class Diagram

| Item | Symbol | Simple Meaning |
|---|---|---|
| **Visibility** | `+`, `-`, `#`, `~` | Public (`+`), Private (`-`), Protected (`#`), Package (`~`) |
| **Counts** | `1`, `0..1`, `1..*`, `*` | Exact 1, optional, 1 or more, 0 or more |
| **Composition vs Aggregation** | `◆──` vs `◇──` | Strong ownership (dies together) vs Loose group |

#### UML Class Diagram: Logistic Management System
```text
+-----------------------+       1   places    1..* +------------------------+
|       Customer        |------------------------->|         Order          |
+-----------------------+                          +------------------------+
| - customerId: int     |                          | - orderId: int         |
| - name: String        |                          | - orderDate: Date      |
| - address: String     |                          | - totalWeight: double  |
+-----------------------+                          +------------------------+
| + placeOrder(): void  |                          | + calculateFee(): float|
| + trackOrder(): String|                          | + cancelOrder(): void  |
+-----------------------+                          +-----------+------------+
                                                               | 1
                                                               | owns (Composition)
                                                               ◆
+-----------------------+        uses    *   1     +-----------+------------+
|        Vehicle        |<-------------------------|        Shipment        |
+-----------------------+                          +------------------------+
| # vehicleId: String   |                          | - trackingNo: String   |
| # capacityKg: double  |                          | - origin: String       |
+-----------------------+                          | - destination: String  |
| + dispatch(): void    |                          | - status: String       |
+-----------+-----------+                          +------------------------+
            ^                                      | + updateStatus(): void |
            | Inheritance (Is-A)                   | + assignDriver(): void |
     +------+------+                               +-----------+------------+
     |             |                                           | *
+----+----+  +-----+-------+                                   | stored in (Aggregation)
|  Truck  |  | CargoPlane  |                                   ◇
+---------+  +-------------+                       +-----------+------------+
| - plate |  | - flightNo  |                       |       Warehouse        |
+---------+  +-------------+                       +------------------------+
                                                   | - hubCode: String      |
                                                   | - city: String         |
                                                   +------------------------+
                                                   | + storeParcel(): void  |
                                                   +------------------------+
```

---

### 4. Step-by-Step Walkthrough of the Logistics Diagram
1. **Customer -> Order (`1` to `1..*`):** One `Customer` can place 1 or many `Order`s. Data stays private (`-`) while actions stay public (`+`).
2. **Order ◆── Shipment (Composition):** Every `Order` tightly owns its `Shipment`—if an order is deleted forever, its shipment entry goes away too.
3. **Vehicle ◁── Truck / CargoPlane (Inheritance):** Both `Truck` and `CargoPlane` inherit `vehicleId` and `capacityKg` from parent `Vehicle` and add their own fields (`plate`, `flightNo`).
4. **Warehouse ◇── Shipment (Aggregation):** A `Warehouse` temporarily holds many `Shipment`s—when parcels ship out, the warehouse still stays!

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Turns straight into Java/Python classes and SQL database foreign keys; exposes bad design early before coding starts.
- **Disadvantages:** Only shows static structure—does not show time order or loops (use Sequence/Activity diagrams for behavior!).
- **Applications:** Designing Java/C++ software, database ER planning, E-Commerce, Banking, and Logistics systems.

---

### 6. Exam Memory Hook
- **3 Box Rows:** Top = **Name**, Middle = **`- data: Type`**, Bottom = **`+ method(): Return`**.
- **Visibility Cheat:** `+` Public, `-` Private, `#` Protected, `~` Package.
- **Diamond Cheat:** **Filled `◆`** = Strong **Composition** (dies together); **Hollow `◇`** = Loose **Aggregation** (lives on).""",
        "examTip": "Draw **3-part class boxes**, **visibility signs (`-`, `+`)**, **multiplicity counts (`1`, `1..*`)**, and clearly show **Association, Aggregation, Composition, and Inheritance**.",
    },
    {
        "id": "se-07",
        "unitNumber": 3,
        "topics": ["Design Patterns"],
        "coreRelevance": 13,
        "primaryQuestion": "What are Design Patterns? Discuss their importance in software engineering and explain any two examples in detail.",
        "sources": [
            ("Winter 2025", "Q.4 OR (a)"),
            ("Summer 2026", "Q.3 OR (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
A **Design Pattern** (from the famous Gang of Four book and Sommerville `Lecture 7`) is a **proven, reusable blueprint** for solving a common software design problem cleanly. Instead of copying ready-made code line-for-line, a design pattern gives you a tested structural recipe (often using OOP inheritance and interfaces) that you can adapt across different apps!

---

### 2. Detailed Explanation

#### 4 Essential Elements of Any Design Pattern (`Lecture 7`)
1. **Name:** A clear short nickname so developers communicate fast (e.g., *"Use Singleton here"*).
2. **Problem:** Explains *when* this trouble shows up and why a naive fix fails.
3. **Solution:** The abstract blueprint of classes and interfaces that fixes it cleanly.
4. **Consequences:** Good gains and trade-offs of using this pattern.

#### Why Design Patterns Are Important in Software Engineering
- **No Reinventing the Wheel:** Reuses battle-tested designs instead of fragile hacks.
- **Shared Team Language:** Saying *"Observer"* instantly tells a teammate the whole setup in one word!
- **Easy Maintenance:** Keeps classes loosely connected so changing one part doesn't break everything else.

#### Three Pattern Groups (Gang of Four)
| Group | What It Helps With | Famous Examples |
|---|---|---|
| **1. Creational** | Creating objects cleanly & safely | **Singleton**, Factory, Builder |
| **2. Structural** | Joining classes into neat shapes | Adapter, Facade, Decorator |
| **3. Behavioral** | Smooth messaging between objects | **Observer**, Strategy, Command |

#### Two Detailed Examples: **Observer** (`Lecture 7`) & **Singleton**

1. **Observer Pattern *(Behavioral — Watch & Notify)*:**
   - **Problem:** Imagine a stock price or weather sensor that needs to update a **Bar Graph**, **Pie Chart**, and **Phone Widget** automatically whenever the number changes—without hardcoding UI widgets inside the data class!
   - **Solution:** Keep a list of `Observer` displays inside `Subject`. Whenever `ConcreteSubject` updates its value, it loops and calls `update()` on every attached observer automatically!
   - **Trade-off:** Keeps data and screens completely separate (**low coupling**), though lots of fast updates can trigger extra UI redraws.

2. **Singleton Pattern *(Creational — Only One Copy Allowed)*:**
   - **Problem:** A **Database Connection Pool** or **App Logger** should only exist **once** across the whole app—making 10 copies wastes memory and clashes!
   - **Solution:** Make the constructor **`private`** (so nobody can call `new`), keep one **`private static`** variable holding the single copy, and give one **`public static getInstance()`** method!

---

### 3. Visual Observer Pattern Diagram (`Lecture 7`)

```text
+-----------------------+              * +-----------------------+
|  <<abstract>> Subject |--------------->| <<interface>> Observer|
+-----------------------+                +-----------------------+
| + attach(Observer)    |                | + update(state)       |
| + detach(Observer)    |                +-----------+-----------+
| + notifyObservers()   |                            ^
+-----------+-----------+                            | implements
            ^                               +--------+--------+
            | extends                       |                 |
+-----------+-----------+          +--------+-------+ +-------+--------+
| ConcreteSubject       |          | PieChartView   | | BarGraphView   |
| (Holds stockPrice)    |          | ConcreteObs A  | | ConcreteObs B  |
+-----------------------+          +----------------+ +----------------+
```

---

### 4. Step-by-Step Worked Examples (Clean Java Code)

#### Example A: Thread-Safe Singleton (`DatabaseManager.java`)
```java
public class DatabaseManager {
    private static volatile DatabaseManager instance;

    // 1. Private constructor blocks calling 'new DatabaseManager()' from outside
    private DatabaseManager() {
        System.out.println("Created single DB Manager.");
    }

    // 2. Global access point creating just ONE object safely
    public static DatabaseManager getInstance() {
        if (instance == null) {
            synchronized (DatabaseManager.class) {
                if (instance == null) {
                    instance = new DatabaseManager();
                }
            }
        }
        return instance;
    }
}
```

#### Example B: Observer (`StockSubject` Updating Views)
```java
interface Observer {
    void update(double newPrice);
}

class StockSubject {
    private final List<Observer> observers = new ArrayList<>();
    private double price;

    public void attach(Observer o) { observers.add(o); }
    public void setPrice(double price) {
        this.price = price;
        for (Observer o : observers) o.update(this.price); // Tell every screen!
    }
}

class MobilePriceView implements Observer {
    public void update(double newPrice) {
        System.out.println("Phone UI updated price: " + newPrice);
    }
}
```

---

### 5. Advantages, Disadvantages & Applications
- **Advantages:** Clean modular code (**MVC** relies on Observer!), fast team communication, easier future updates.
- **Disadvantages:** Using fancy patterns in tiny simple scripts adds needless extra classes.
- **Applications:** **Observer:** Excel charts, Android `LiveData`, YouTube channel subscribe alerts; **Singleton:** SQLite `DBHelper` instance, Logger, Settings manager.

---

### 6. Exam Memory Hook
- **4 Pattern Parts:** **Name, Problem, Solution, Consequences**.
- **3 GoF Groups:** **Creational** (Singleton), **Structural** (Adapter), **Behavioral** (Observer).
- **Singleton 3 Rules:** `private` constructor + `private static` instance + `public static getInstance()`.
- **Observer Idea:** `1` Subject calls `update()` on `many` subscribed Observers!""",
        "examTip": "State the **4 parts (Name, Problem, Solution, Consequences)**, list the **3 GoF categories**, and show **Singleton + Observer** code/UML.",
    },
    {
        "id": "se-08",
        "unitNumber": 3,
        "topics": ["Architectural Styles & Pipe-and-Filter"],
        "coreRelevance": 12,
        "primaryQuestion": "Define Architectural Style. Describe various types of architectural styles and explain the Pipe-and-Filter architecture in detail.",
        "sources": [
            ("Winter 2025", "Q.5 (b)"),
            ("Summer 2026", "Q.3 (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
An **Architectural Style** (or **Architectural Pattern** in Sommerville `Lecture 6`) is a **standard big-picture layout plan** describing how the main parts of a software system are organized and how data moves between them. Just like buildings have distinct architectural styles (skyscrapers vs. ranch houses), software uses styles like **MVC, Layered, Client–Server, Repository, and Pipe-and-Filter** so apps stay organized, scalable, and easy to maintain.

---

### 2. Detailed Explanation

#### 5 Common Architectural Styles (`Lecture 6`)
1. **Model–View–Controller (MVC):** Splits an app into 3 parts—**Model** (data/rules), **View** (UI display), and **Controller** (user clicks)—so UI and logic stay cleanly separate.
2. **Layered Architecture:** Stacks code into neat horizontal layers (UI -> Business Rules -> Data Access -> Database) where each layer talks *only* to the layer right beneath it (easy to swap layers safely!).
3. **Repository Architecture:** Puts all shared data into one central database (**Repository**) so many tools (like an IDE's editor, compiler, and debugger) work together over the same files.
4. **Client–Server Architecture:** Splits work between **Servers** (offering web, print, or movie streaming services) and **Clients** asking for them over a network.
5. **Pipe-and-Filter Architecture:** Sends raw data step-by-step through a chain of independent worker stages (**Filters**) connected by data streams (**Pipes**).

#### Deep Dive: Pipe-and-Filter Architecture (`Lecture 6` Fig. 6.13)
- **Two Simple Parts:**
  - **Filters (Workers):** Independent processing blocks—each Filter reads incoming data, does **one focused job** (filter, sort, format, calculate), and passes output along without knowing who sits before or after it!
  - **Pipes (Tubes):** One-way data channels carrying output from one Filter straight into the next Filter (just like the **`|`** symbol in Linux/UNIX commands!).
- **Two Ways to Run:** Either **Batch Sequential** (finish Filter 1 on *all* bills before Filter 2 starts) OR **Streaming Parallel** (Filters work simultaneously as data flows through).
- **Important Limit (`Lecture 6`):** Because data flows one-way straight through, Pipe-and-Filter is **NOT good for interactive button-clicking GUI apps**.

---

### 3. Visual Pipeline & Architectural Style Table

```text
Simple Concept:
+--------+   Pipe   +----------+   Pipe   +----------+   Pipe   +------+
| Source | -------> | Filter 1 | -------> | Filter 2 | -------> | Sink |
+--------+          +----------+          +----------+          +------+

Sommerville Invoice Example (Lecture 6 Fig. 6.13):
[Issued Invoices] ---> (Read Invoices) ---> (Check Payments) ---> [Print Receipts]
                                                   |
                                                   +---> (Find Unpaid Due) ---> [Send Reminders]
```

| Architectural Style | How Parts Are Organized | Best Real-Life Use |
|---|---|---|
| **Layered** | Horizontal tiers (`UI -> Logic -> DB`) | Web backends, OS network layers |
| **Client–Server** | Central Servers + many Clients over internet | Web browsers, Cloud APIs, Netflix |
| **Repository** | 1 central shared store accessed by tools | IDEs (VS Code), CAD tools |
| **MVC** | Separates Model, View & Controller | Interactive web & Android GUIs |
| **Pipe-and-Filter** | Chain of Filters joined by 1-way Pipes | **UNIX commands, Compilers, Billing batch jobs** |

---

### 4. Step-by-Step Worked Examples

#### Example A: UNIX Shell Pipe-and-Filter Command
Finding the top 5 error lines in a huge server log file:
```bash
cat server.log | grep "ERROR" | sort | uniq -c | sort -nr | head -n 5
```
- `cat` emits lines -> `grep` filters errors -> `sort` orders them -> `uniq -c` counts repeats -> `head` outputs top 5! Each small tool does **one clean job** and passes data via **`|`** pipes!

#### Example B: Compiler (`Lecture 6`)
`Source Code` -> **[Scanner]** -> *(Tokens)* -> **[Parser]** -> *(Syntax Tree)* -> **[Checker]** -> **[Code Generator]** -> `Machine Code`.

---

### 5. Advantages & Disadvantages (`Lecture 6` Slide 34)
- **Advantages:** Easy to understand, matches natural step-by-step office workflows, Filters are super easy to reuse or add later, and runs fast in parallel.
- **Disadvantages:** Every Filter wastes some CPU parsing text/data in and turning it back out into the agreed pipe format; **cannot handle interactive GUI click loops**.
- **Applications:** Compilers, UNIX/Linux terminal commands, Billing/ETL data cleanup, Video/Audio converters (`FFmpeg`).

---

### 6. Exam Memory Hook
- **5 Architectural Styles:** **MVC, Layered, Repository, Client–Server, Pipe-and-Filter**.
- **Pipe-and-Filter Formula:** **Source -> Filter -> Pipe -> Filter -> Sink** (just like UNIX `|`).
- **Caveat from Slides:** **Not suitable for interactive GUI apps**, and has extra parsing work between filters!""",
        "examTip": "Compare 4–5 standard styles in a table, draw **`Source -> Filter -> Pipe -> Filter -> Sink`** + Sommerville's invoice example, and give the UNIX shell command.",
    },
    {
        "id": "se-09",
        "unitNumber": 4,
        "topics": ["Availability vs. Reliability"],
        "coreRelevance": 13,
        "primaryQuestion": "Compare Availability and Reliability in software systems with definitions, metrics, and suitable examples.",
        "sources": [
            ("Winter 2025", "Q.4 (b)"),
            ("Summer 2026", "Q.4 (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Reliability** and **Availability** measure how dependable a software system is (`Unit 4` / Sommerville Ch. 11). **Reliability** asks *"Does the software keep running smoothly **without breaking or giving wrong answers**?"*, whereas **Availability** asks *"When a user opens the system right now, **is it awake and ready to serve**?"*

---

### 2. Detailed Explanation

#### The Crucial Difference: Repair Speed!
- **Reliability** counts only *how often* failures happen.
- **Availability** cares about **how often it fails AND how fast it repairs itself (`MTTR`)** AND *what time of day* it fails!
- **Sommerville's Famous System A vs. System B Example (`Unit 4`):**
  - **System A** fails only **once a year**, but takes **6 hours** to fix (`360 minutes downtime/year`).
  - **System B** fails **once a month** (12x more often — *less reliable*), but restarts in **5 minutes** (`12 × 5 = 60 minutes downtime/year`)!
  - Result: **System A is more Reliable**, while **System B is 6x more Available**! (Also, 1 hour offline at 3 AM bothers few people, whereas 10 minutes down at 2 PM hurts thousands!)

#### Three Important Metrics Used (`Unit 4` Ch. 11)
1. **POFOD (Probability of Failure on Demand):** Chance that 1 user demand fails (e.g., $\text{POFOD} = 0.001$ = 1 failure per 1,000 requests). Best for **rare critical safety checks** like factory emergency shutoffs.
2. **ROCOF (Rate of Occurrence of Failures) & MTTF:** How many failures occur per hour/day (e.g., 2 failures/hour $\implies$ Mean Time To Failure $\text{MTTF} = 30\text{ min}$). Best for **high-volume steady requests**.
3. **AVAIL (Availability Formula):** Percentage of total time the system is ready and working:
   $$A = \frac{\text{MTTF}}{\text{MTTF} + \text{MTTR}}$$
   *(Where $\text{MTTF}$ = Mean Time To Failure, $\text{MTTR}$ = Mean Time To Repair.)*

---

### 3. Direct Comparison Table & Uptime Reference Table

| Point | Software Reliability | Software Availability |
|---|---|---|
| **Plain Question** | *"Does it crash or compute wrongly?"* | *"Is it UP and answering users right now?"* |
| **Definition** | Probability of **failure-free running** over time | Probability of being **ready to work** at any moment |
| **Counts Repair Time (`MTTR`)?** | **No** (only measures up until failure) | **Yes!** Fast restarts raise Availability dramatically |
| **Main Metrics** | **POFOD**, **ROCOF**, **MTTF** | **AVAIL** ($A = \frac{\text{MTTF}}{\text{MTTF}+\text{MTTR}}$) |
| **Where #1 Priority** | Flight Control, Medical radiation doses | Telecom switches, Bank ATM network, Online shops |

#### What Availability Numbers Mean in Real Life (Sommerville Fig. 11.4)
| Availability (`AVAIL`) | Uptime % | Maximum Downtime Allowed Per 24 Hours |
|---|---|---|
| **0.9** | 90% | 144 minutes (~2.4 hours/day) |
| **0.99** | 99% | 14.4 minutes/day |
| **0.999** | 99.9% | ~84 seconds/day (`86.4 s`) |
| **0.9999** | 99.99% ("Four Nines") | ~8.4 seconds/day (~1 minute per week!) |

---

### 4. Step-by-Step Worked Examples
1. **When Reliability Matters More Than Availability (Airplane / Medical Machine):**
   - If a plane's flight computer or radiation dosage system detects a math glitch, delivering a *wrong* calculation kills people—so it prefers shutting down safely rather than risking a wrong output (**Reliability comes first!**).
2. **When Availability Matters More Than Reliability (Telephone Exchange / Online Store):**
   - In a telephone switch (`Unit 4`), if a tiny glitch drops a connection setup, the switch resets and retries in 0.2 seconds automatically—users barely even notice (**Availability comes first!**).
3. **Quick Math Check:** If a web server runs $\text{MTTF} = 99\text{ hours}$ before failing and takes $\text{MTTR} = 1\text{ hour}$ to fix:
   $$A = \frac{99}{99 + 1} = 0.99 \text{ (99\% Availability = 14.4 mins down/day)}$$

---

### 5. Practical Value
- Helps teams write clear measurable SLA contracts (`0.9999` uptime) instead of vague promises (*"always fast"*), and stops wasting money over-engineering non-critical tools.

---

### 6. Exam Memory Hook
- **Golden Formula:** $A = \frac{\text{MTTF}}{\text{MTTF} + \text{MTTR}}$ (**Faster Repair = Higher Availability!**).
- **3 Metrics:** **POFOD** (per request), **ROCOF** (per hour), **AVAIL** (uptime ratio).
- **Uptime Shortcuts:** `0.9` = **144 min/day**, `0.99` = **14.4 min/day**, `0.999` = **84 s/day**, `0.9999` = **8.4 s/day**.
- **Best Contrast:** **Airplane / Medical** = Reliability First vs **Telecom Switch / Amazon Shop** = Availability First.""",
        "examTip": "Include **$A = \\text{MTTF}/(\\text{MTTF}+\\text{MTTR})$**, the 24-hour downtime table, and **Flight Control (Reliability)** vs **Telecom/Web Shop (Availability)**.",
    },
    {
        "id": "se-10",
        "unitNumber": 5,
        "topics": ["Risk Identification & Management"],
        "coreRelevance": 13,
        "primaryQuestion": "What is Risk Management in software projects? Explain the steps involved in risk identification, analysis, planning, and monitoring.",
        "sources": [
            ("Winter 2025", "Q.5 (a)"),
            ("Summer 2026", "Q.5 (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Software Risk Management** (Sommerville Ch. 22) means **spotting future trouble early, checking how likely and dangerous it is, preparing backup plans, and keeping watch** so problems don't wreck your deadline, budget, or software quality! A **risk** is anything uncertain that *might* go wrong and cause loss.

---

### 2. Detailed Explanation

#### 3 Main Types of Software Risks (Sommerville)
1. **Project Risks:** Threaten schedule or staff (e.g., senior developer quits mid-project, hardware arrives late).
2. **Product Risks:** Threaten software quality or speed (e.g., third-party database library runs too slowly or has bugs).
3. **Business Risks:** Threaten company survival or sales (e.g., a rival launches a better app first, budget gets cut).

#### The 4 Continuous Steps of Risk Management
1. **Step 1 — Risk Identification (List Possible Problems):**
   - Use checklists and team brainstorming to list everything that could go wrong across **Staff, Technology, Tools, Requirements, Schedule Estimates, and Organization**.
2. **Step 2 — Risk Analysis (Score & Rank Top Risks):**
   - Rate each risk on two scales:
     - **Probability (How likely?):** Very Low (<10%) up to Very High (>75%).
     - **Impact / Consequence (How bad if it hits?):** Insignificant, Tolerable, Serious, or Catastrophic.
   - Compute **Risk Exposure ($R_{\text{exp}} = \text{Probability} \times \text{Impact}$)** and pick the **Top 10 biggest risks** to focus on!
3. **Step 3 — Risk Planning (Make Action Plans):**
   - For each major risk, write one of three clear plans:
     - **Avoidance Plan (Stop it from happening):** e.g., reject an unstable beta library and use a proven stable library instead.
     - **Minimization / Mitigation Plan (Make damage smaller):** e.g., cross-train 2 developers on critical modules so if one gets sick or quits, work keeps moving!
     - **Contingency Plan (Plan B backup):** Keep emergency budget or a backup cloud server ready just in case it strikes!
4. **Step 4 — Risk Monitoring (Keep Watching Every Week):**
   - Re-check warning signs at every weekly meeting or Sprint Review—lowering risks that fade away and escalating new threats inside the **Risk Register**.

---

### 3. Visual Cycle & Sample Risk Register Table

```text
+---------------------+     Risk List      +----------------------+
| 1. Risk             | -----------------> | 2. Risk Analysis     |
|    Identification   |                    | (Chance x Impact)    |
+---------------------+                    +----------+-----------+
          ^                                           |
          | Keep Checking Every Week                  v
+---------+-----------+    Backup Plans    +----------+-----------+
| 4. Risk Monitoring  | <----------------- | 3. Risk Planning     |
| (Watch Warning Signs|                    | (Avoid / Mitigate /  |
+---------------------+                    |  Plan B Contingency) |
                                           +----------------------+
```

| Risk ID | Risk Example | Type | Chance | Impact | Simple Action Plan |
|---|---|---|---|---|---|
| **R-01** | Senior Android developer quits | Project | Medium (40%) | Serious | **Mitigate:** Pair coding + docs.<br>**Plan B:** Freelancer backup. |
| **R-02** | Payment gateway API too slow | Product | Low (20%) | Serious | **Avoid:** Test load early & add timeout queue. |
| **R-03** | Client keeps changing features | Project | High (65%) | Serious | **Mitigate:** Run 2-week Agile sprints & lock sprint tasks. |

---

### 4. Step-by-Step Real-World Example (Banking KYC App)
1. **Identify:** Team spots a risk that the Face-Scan KYC library struggles in dim room lighting.
2. **Analyze:** **Probability = High (60%)**, **Impact = Serious** (banks will reject release!).
3. **Plan:** **Avoid:** Test 2 backup vendors during Week 1; **Plan B (Contingency):** Add quick OTP + photo upload fallback if camera scan fails!
4. **Monitor:** Track lighting accuracy weekly in QA—once accuracy beats 98%, mark the risk safely Low!

---

### 5. Advantages & Limitations
- **Advantages:** Solves fatal project/tech disasters months early instead of panicking right before deadlines; keeps clients informed honestly.
- **Limitations:** Writing giant risk spreadsheets for tiny low-exposure issues wastes time—focus only on your Top 10 biggest risks!

---

### 6. Exam Memory Hook
- **4 Steps:** **Identify -> Analyze ($P \times \text{Impact}$) -> Plan -> Monitor**.
- **3 Categories:** **Project** (schedule/people), **Product** (quality/tech), **Business** (market/budget).
- **3 Plans:** **Avoid** (prevent), **Mitigate** (lessen damage), **Contingency** (Plan B backup)!""",
        "examTip": "Explain all **4 stages (Identify -> Analyze -> Plan -> Monitor)**, give examples of **Project/Product/Business risks**, and distinguish **Avoid vs Mitigate vs Contingency**.",
    },
    {
        "id": "se-11",
        "unitNumber": 5,
        "topics": ["Software Quality & Standards"],
        "coreRelevance": 12,
        "primaryQuestion": "Define Software Quality and explain the main attributes of high-quality software.",
        "sources": [
            ("Winter 2025", "Q.4 OR (b)"),
            ("Summer 2026", "Q.5 (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Software Quality** (Pressman & ISO/IEC 25010) means building software that satisfies **three promises**: (1) **explicit user requirements** written in the SRS, (2) **official coding & design standards**, and (3) **implicit everyday expectations** (even if not written down, users naturally expect software to be safe, fast, and crash-free!). In short: good quality means **"fitness for purpose"**.

---

### 2. Detailed Explanation: 8 Main Attributes of High-Quality Software (ISO 25010 & Sommerville)

*(McCall organizes software quality across **Product Operation** [how it runs today], **Product Revision** [how easy to fix tomorrow], and **Product Transition** [moving to new platforms], while modern **ISO/IEC 25010** lists 8 crisp attributes:)*

1. **Correctness / Functional Fit:** Actually performs every job users asked for without wrong math or missing steps.
2. **Reliability:** Keeps running smoothly without crashing and recovers safely if a file is missing or internet drops.
3. **Security:** Protects private user passwords/money from hackers and blocks unauthorized users.
4. **Usability & Accessibility:** Easy to learn, clean screens, helpful error messages (*"Wrong password"* instead of *"Error 502"*), and readable fonts.
5. **Performance / Efficiency:** Responds quickly, avoids lagging, and doesn't drain phone battery or waste server RAM.
6. **Maintainability:** Clean modular code with comments and tests so developers can easily fix bugs or add new features later!
7. **Portability:** Easy to move and run on Windows, Linux, Android, iOS, or different cloud providers.
8. **Compatibility:** Works smoothly alongside other apps and APIs (JSON, REST, SQL databases).

*(Important Trade-Off Tip: You cannot max out everything at 100% simultaneously—strong Security checks add tiny delays to Performance, so good architects balance what matters most for each project!)*

---

### 3. Visual Tree & Quality Trade-Off Table

```text
                        [ SOFTWARE QUALITY ]
                                  |
     +----------------------------+----------------------------+
     |                            |                            |
     v                            v                            v
[For End-Users Today]      [Safety & Uptime]            [For Developers Tomorrow]
- Functional Correctness   - Reliability (Low crashes)  - Maintainability
- Usability / Clean UI     - Security & Privacy         - Testability
- Fast Performance         - Compatibility (APIs)       - Portability
```

| Quality Attribute | Simple Meaning | Top Priority In | Trade-Off Watchout |
|---|---|---|---|
| **Reliability** | Rarely crashes; accurate results | Airplanes, Pacemakers, Banks | Deep testing takes longer upfront |
| **Performance** | Super fast response & low RAM | Games, Stock Trading | Heavy caching can risk stale data |
| **Security** | Blocks hackers & leaks | Banking, Healthcare, Gov | Extra logins/encryption slow things slightly |
| **Maintainability** | Easy to read, fix & upgrade | Long-life SaaS & Enterprise apps | Splitting too many tiny files adds structure work |
| **Usability** | Easy & pleasant for users | Mobile & Shopping apps | Fancy animations can use more battery |

---

### 4. Step-by-Step Worked Example (University Online Exam Portal)
Suppose 50,000 students log in together for an online exam:
1. **Security:** Encrypts exam papers and verifies student identity so questions don't leak.
2. **Reliability & Availability:** Auto-saves MCQ answers every 10 seconds to browser storage + replicated servers so Wi-Fi drops never lose answers!
3. **Usability & Performance:** Clean distraction-free layout opening rapidly even on cheap budget phones.
4. **Maintainability:** Clean modular backend so teachers can add new question types next semester without breaking grading!

---

### 5. Advantages & Practical Balance
- **Benefits:** Since fixing messy software later costs far more than building it initially (`Lecture 1`), clean quality slashes future maintenance bills and builds massive user trust!
- **Trade-Off:** Over-engineering extreme 99.999% nuclear-grade safety into a simple college event app wastes budget and slows launch—always tailor quality targets to real risk!

---

### 6. Exam Memory Hook
- **Definition 3 Promises:** **Written SRS rules** + **Coding Standards** + **Unwritten user expectations** (fast, safe, crash-free).
- **7–8 Attributes Mnemonic — "F-R-U-S-P-M-P":** **F**unctional, **R**eliable, **U**sable, **S**ecure, **P**erformant, **M**aintainable, **P**ortable (+ Compatible).
- **McCall's 3 Axes:** **Operation** (today), **Revision** (fixing), **Transition** (moving platforms).""",
        "examTip": "Define quality via **written SRS + standards + unwritten user expectations**, then clearly list and explain 6+ **ISO 25010 quality attributes**.",
    },
    {
        "id": "se-12",
        "unitNumber": 1,
        "topics": ["Layered Software Engineering"],
        "coreRelevance": 10,
        "primaryQuestion": "What is Software Engineering? Explain Software Engineering as a layered approach.",
        "sources": [
            ("Summer 2026", "Q.1 (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Software Engineering** (Sommerville `Lecture 1` & Pressman) is a disciplined engineering field that uses systematic **theories, clear methods, step-by-step processes, and automated tools** to build reliable, affordable, easy-to-maintain software. Roger Pressman draws Software Engineering cleanly as a **4-layer technology stack**, built from the ground up on a solid base of **Quality**.

---

### 2. Detailed Explanation: Why & How the 4 Layers Work

Just hacking code together randomly creates messy, fragile software that costs huge money to fix later (**maintenance costs far more than first-time coding** — `Lecture 1`). Pressman's 4 stacked layers fix this (from **Bottom Foundation -> Top**):

1. **Layer 1 (Bottom Bedrock) — A Quality Focus:**
   - Every strong engineering team starts with a commitment to **quality** (clean reviews, zero shortcuts, continuous improvement). Without caring about quality, fancy tools just produce buggy apps faster!
2. **Layer 2 — Process Layer:**
   - Acts as the **"glue"** holding everything together so projects finish on time.
   - Sets the overall game plan (`Waterfall` or `Agile Scrum`) covering 5 core tasks: **Communication -> Planning -> Modeling -> Construction -> Deployment**, plus tracking risks and versions.
3. **Layer 3 — Methods Layer:**
   - Gives engineers the actual **technical *"how-to"*** skills inside each stage!
   - Includes interviewing users, writing SRS docs, drawing **UML Diagrams** (`Class`, `Sequence`), clean OOP coding, and testing (**Unit, Integration, Black-Box/White-Box**).
4. **Layer 4 (Top Layer) — Tools Layer:**
   - Provides **automated software helpers** that speed up Processes and Methods!
   - Includes IDEs (**Android Studio**, VS Code), Version Control (**Git / GitHub**), **JUnit**, **Docker**, and **Jenkins / GitHub Actions**.

---

### 3. Visual 4-Layer Stack & Summary Table

```text
+-------------------------------------------------------------------+
|                   4. TOOLS LAYER (Top Automation)                 |
|      Android Studio, Git/GitHub, JUnit, Docker, Jenkins CI/CD     |
+-------------------------------------------------------------------+
|                   3. METHODS LAYER (Technical How-To)             |
|    Requirements Elicitation, UML Models, OOP, Unit/Sys Testing    |
+-------------------------------------------------------------------+
|                   2. PROCESS LAYER (The Glue / Schedule Plan)     |
|     Agile Scrum / Waterfall (Comm -> Plan -> Model -> Build)      |
+-------------------------------------------------------------------+
|               1. A QUALITY FOCUS LAYER (Solid Foundation)         |
|          ISO Standards, Peer Reviews, Defect Prevention           |
+-------------------------------------------------------------------+
```

| Layer (Bottom -> Top) | Simple Role | Real Example |
|---|---|---|
| **1. Quality Focus** | Base culture of doing things right | Peer Code Reviews & ISO Standards |
| **2. Process** | Game plan & schedule glue | 2-Week Agile Scrum Sprints |
| **3. Methods** | Technical engineering skills | UML Class Diagrams & Unit Testing |
| **4. Tools** | Automated software productivity helpers | Git, VS Code, Gradle, JUnit |

---

### 4. Step-by-Step Worked Example (Mobile Banking App)
1. **Quality Focus:** Company rules state zero merge without peer check + OWASP security testing.
2. **Process:** Squad works in 2-week **Agile Scrum** sprints from planning to user demo.
3. **Methods:** Analysts draw UML Use Cases & Sequence flows; engineers code clean OOP classes and write JUnit tests.
4. **Tools:** Built in **Android Studio**, tracked on **GitHub**, auto-tested via **GitHub Actions** and **Firebase Crashlytics**!

---

### 5. Advantages & Caution
- **Advantages:** Keeps every tool serving real engineering steps inside a predictable quality-first schedule.
- **Caution:** Never forget **Quality Focus** is at the **bottom foundation**—if you ignore quality and just throw tools around, projects fail!

---

### 6. Exam Memory Hook
- **Exact Order (Bottom -> Top):** **1. Quality Focus -> 2. Process -> 3. Methods -> 4. Tools**.
- **Common Exam Trap:** Students accidentally swap Tools and Quality—always put **Quality Focus at the BOTTOM base**, and **Tools at the TOP**!
- **Glue Phrase (Pressman):** **Process** is the *"glue holding the layers together."*""",
        "examTip": "Draw Pressman's exact 4-layer stack (**Quality Focus at bottom -> Process -> Methods -> Tools at top**)!",
    },
    {
        "id": "se-13",
        "unitNumber": 1,
        "topics": ["Waterfall & Prototyping Process Models"],
        "coreRelevance": 9,
        "primaryQuestion": "Explain the Prototyping Model with its steps, advantages, and disadvantages.",
        "sources": [
            ("Winter 2025", "Q.5 OR (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
The **Prototyping Model** (Sommerville `Lecture 2`) is an iterative development model where engineers quickly build a **working sample model (prototype)** of an app early on—letting real users click through screens and discover what they truly want **before** spending months building the full production software!

---

### 2. Detailed Explanation

#### 2 Types of Prototypes
1. **Throwaway (Exploratory) Prototype *(Sommerville Best Practice for Unclear Ideas)*:**
   - Quickly mocks up **confusing or risky screens** while skipping heavy security, database tuning, and error handling.
   - Once users click through and confirm exact requirements, **throw the rough prototype away completely** and build the real production software cleanly from scratch!
2. **Evolutionary Prototype:**
   - Starts with a solid clean foundation for well-understood core features and keeps growing and improving that same codebase until it becomes the live product.

#### 5 Clear Steps of the Prototyping Process (`Lecture 2` Slide 35)
1. **Set Goals (Establish Objectives):** Decide what part needs testing (e.g., testing the dashboard screens or mobile checkout flow).
2. **Pick What Goes In (Define Functionality):** Choose which quick screens to build now and skip slow things like backup/error logs temporarily.
3. **Build Quick Prototype:** Rapidly create clickable screens or scripts using UI design tools or fast frameworks.
4. **Let Users Try It (Evaluate):** Watch customers test-drive the sample—they immediately point out missing buttons or confusing flows!
5. **Refine or Rebuild Properly:** Update the requirements list; either refine the demo once more OR **discard the throwaway mockup** and start clean production engineering!

---

### 3. Visual Process Flow & Comparison Table

```text
+-----------------------+     +-----------------------+     +--------------------+
| 1. Set Objectives     | --> | 2. Pick Features      | --> | 3. Build Fast      |
| (What to explore)     |     | (Skip heavy extras)   |     |    Prototype       |
+-----------------------+     +-----------------------+     +---------+----------+
                                                                      |
         +---------------- Repeat if still unclear -------------------+
         |                                                            v
+--------+--------------+     +-----------------------+     +--------------------+
| Clean Final Build     | <-- | Freeze Final SRS      | <-- | 4. User Evaluation |
| (Discard Throwaway!)  |     | Specification         |     | (Fix Real Needs!)  |
+-----------------------+     +-----------------------+     +--------------------+
```

| Point | Throwaway Prototype | Evolutionary Prototype |
|---|---|---|
| **Main Goal** | Discover unclear customer wishes fast | Deliver early working core & grow it |
| **Code Quality** | Rough & messy (no error/security tuning) | Clean structured architecture from Day 1 |
| **What Happens Next** | **Thrown away** after SRS locks | **Refined** straight into live final app |
| **Biggest Risk** | Boss forces shipping rough demo straight live! | Constant changes strain early structure |

---

### 4. Step-by-Step Worked Example (College Attendance App)
1. **Goal:** Professors aren't sure how marking attendance on a phone should look.
2. **Quick Demo (4 Days):** Team makes a clickable screen with fake student lists (no real DB or login yet).
3. **User Evaluation:** Three teachers try it in class and realize clicking 60 present checkboxes takes forever—they want a **"Mark All Present, Tap Only Absentees"** button!
4. **Clean Rebuild:** Analysts update the SRS with that inverse toggle, **throw away the fake demo**, and build the real secure Android/SQLite app cleanly!

---

### 5. Advantages & Disadvantages (`Lecture 2` Slides 34 & 37)
- **Advantages:** Matches real user needs far better than reading 100-page text docs, improves UI comfort, and catches wrong assumptions in days instead of months!
- **Disadvantages (`Slide 37` Warning):** Clients seeing a working mockup often pressure teams to ship that rough prototype straight to customers—leaving undocumented, slow, buggy code with missing security checks! Also adds small upfront demo time.
- **Applications:** Interactive mobile/web apps, startups with fuzzy early ideas, checking UI layouts.

---

### 6. Exam Memory Hook
- **5 Steps:** **Set Goals -> Pick Features -> Build Quick -> User Evaluates -> Freeze SRS & Discard/Rebuild**.
- **2 Types:** **Throwaway** (*build fast -> learn -> throw away!*) vs **Evolutionary** (*build clean -> keep growing*).
- **Slide 37 Warning:** **Never ship a throwaway prototype live**—it lacks error checking, docs, security, and speed tuning!""",
        "examTip": "Separate **Throwaway** vs **Evolutionary** prototyping clearly and emphasize the danger of shipping undocumented prototype code to production.",
    },
    {
        "id": "se-14",
        "unitNumber": 2,
        "topics": ["Stories & Scenarios"],
        "coreRelevance": 9,
        "primaryQuestion": "Discuss User Stories and Scenarios in Requirements Engineering with a suitable example.",
        "sources": [
            ("Winter 2025", "Q.3 (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**User Stories** and **Scenarios** are two friendly, people-focused ways to capture what users need during Requirements Engineering (`Lecture 3` & `Lecture 4`). A **User Story** is a short 1-sentence wish card explaining *who* wants something, *what* they want, and *why*. A **Scenario** expands that story into a full **step-by-step real-life usage walkthrough**, showing what goes right, what might go wrong, and how it finishes!

---

### 2. Detailed Explanation

#### 1. User Stories (Short Agile Planning Cards)
- Written cleanly in one simple template:
  > **"As a `[Role]`, I want `[Feature / Goal]`, so that `[Reason / Benefit]`."**
- **Good Story Rule (`INVEST`):** Keep stories **I**ndependent, **N**egotiable, **V**aluable, **E**stimable, **S**mall (fits in 1 Sprint), and **T**estable (paired with clear pass/fail rules).

#### 2. Structured Scenarios (Sommerville `Lecture 4` Slide 61)
People explain real work far better through stories than dry abstract lists! According to Sommerville, a complete Scenario describes **5 parts**:
1. **Starting Situation:** What state the user and system are in before starting.
2. **Normal Flow (Happy Path):** Step-by-step normal actions when everything works cleanly.
3. **What Can Go Wrong (Exceptions):** Errors, invalid clicks, or network failures and how the system warns or saves safely.
4. **Concurrent Activities:** Anything else happening in the background at the same time (like locking a record or syncing).
5. **End State:** Exact final state after the task finishes!

---

### 3. Quick Comparison Table & Flow Bridge

| Feature | User Story | Scenario |
|---|---|---|
| **Size & Look** | Short 1-sentence card (`As a... I want...`) | Full detailed step-by-step story |
| **Main Job** | Sprint backlog planning & starting conversations | Finding hidden edge cases & QA **Scenario Tests** |
| **Covers Errors & Edges?** | Usually just brief acceptance notes | **Yes** — explicitly shows *What can go wrong* & *End state* |

```text
[User Story Card]  --> Expands into --> [5-Part Scenario Walkthrough]  --> Creates --> [Use Case / Sequence & QA Tests]
```

---

### 4. Step-by-Step Worked Example (Clinic Doctor Prescribing Medicine — `MHC-PMS`)

#### Part A: User Story Card
> **Story `US-14`:** *"As a **Clinic Doctor**, I want the app to **check new medicines against a patient's saved allergies**, so that **patients never suffer accidental drug reactions**."*

#### Part B: Full 5-Part Sommerville Scenario
1. **Starting Situation:** Dr. Nair is logged into the clinic computer viewing patient **Meera Shah's** file, which lists `"Penicillin Allergy"`.
2. **Normal Flow:** Dr. Nair opens *"New Prescription"*, picks `"Amoxicillin 500mg"`, sets dosage `"1 tab 3x/day"`, and hits *"Save"*.
3. **What Can Go Wrong (Exception Flow):** The system recognizes *"Amoxicillin"* is a Penicillin drug and pops up a red warning: *"ALLERGY ALERT: Patient is allergic to Penicillin!"* Dr. Nair either swaps to *"Azithromycin"* OR clicks *"Override Warning"* and types a required medical reason.
4. **Concurrent Activities:** While editing, the app locks Meera's chart against duplicate edits by a nurse and updates clinic pharmacy inventory.
5. **End State:** The safe checked prescription saves with timestamp and doctor ID, prints for pharmacy pickup, and logs in Meera's audit history.

---

### 5. Advantages & Limitations
- **Advantages:** Real doctors, cashiers, or teachers spot missing rules immediately in real-life Scenarios; scenarios also turn directly into **QA Release Tests** (`Unit 4`).
- **Disadvantages:** Relying solely on individual story cards without high-level diagrams can miss system-wide goals like total concurrent user load or global security rules.
- **Applications:** Agile Sprint planning, Healthcare & ERP design workshops, writing User Acceptance Tests (UAT).

---

### 6. Exam Memory Hook
- **User Story Formula:** `"As a [Role], I want [Goal], so that [Benefit]."`
- **Sommerville's 5 Scenario Parts:** **Start Situation** -> **Normal Flow** -> **What Can Go Wrong** -> **Concurrent Tasks** -> **End State**.
- Remember: **Stories** tell *who & why*; **Scenarios** walk through *every step + errors*!""",
        "examTip": "Write the exact **`As a [role], I want [goal], so that [reason]`** template for Stories and a **4–5 part Scenario (Start, Normal, Exception, End)**.",
    },
    {
        "id": "se-15",
        "unitNumber": 2,
        "topics": ["UML Use Case, Sequence & Activity Diagrams"],
        "coreRelevance": 10,
        "primaryQuestion": "Draw and explain a UML Use Case Diagram for an Online Train Ticket Booking System.",
        "sources": [
            ("Summer 2026", "Q.2 (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
A **UML Use Case Diagram** (`Lecture 4/5` & `SE MODEL.pdf` Fig. 5-11) is a high-level diagram showing **what a software system does from an outsider's view**. It puts stick-figure **Actors** outside a **System Boundary** box, draws **Use Cases** (features inside ovals) inside the box, and connects them with lines plus optional **`<<include>>`** and **`<<extend>>`** dashed arrows!

---

### 2. Detailed Explanation: 4 Key Symbols

1. **System Boundary Box (`[ Online Train Booking ]`):** Big rectangle enclosing all system tasks—anything inside is built by our app, actors stay outside!
2. **Actors (Outside Stick Figures / Boxes):**
   - **Primary Actors (Left):** People who initiate tasks (`Passenger`, `Railway Admin`).
   - **Secondary Actors (Right):** Outside third-party helpers our app calls (`Payment Gateway`).
3. **Use Cases (Ovals Inside Box):** Verb–noun actions (`Search Trains`, `Book Ticket`, `Cancel Ticket`).
4. **Dashed Relationships (`<<include>>` vs. `<<extend>>`):**
   - **`<<include>>` (Always Required):** Base task *must* run this subtask every time (e.g., `Book Ticket` **always includes** `Authenticate User` and `Process Payment` — arrow points **toward** the included subtask!).
   - **`<<extend>>` (Optional / Conditional):** Only runs sometimes when a special option is picked (e.g., `Apply Senior/Student Discount` optionally extends `Book Ticket` — arrow points **toward** the main base Use Case!).

---

### 3. UML Use Case Diagram: Online Train Ticket Booking System

```text
                         +-------------------------------------------------------+
                         |         Online Train Ticket Booking System            |
                         |                                                       |
                         |   ( Search Trains & Check PNR/Seats )                 |
                         |         ^                                             |
                         |         | <<include>>                                 |
+--------------+         |   +-----+-------------+        <<include>>            |    +-------------------+
|  Passenger   |---------+-->|   ( Book Ticket ) |------------------------------>|--->|  Payment Gateway  |
| (Primary)    |         |   +-----+------+------+   ( Process Payment )         |    | (Secondary Actor) |
+------+-------+         |         |      ^                                      |    +-------------------+
       |                 |         |      | <<extend>>                           |
       |                 |         v      |  [If concession/quota picked]        |
       |                 |  <<include>>   +------ ( Apply Discount/Quota )       |
       |                 |  ( Authenticate User )                                |
       |                 |                                                       |
       +-----------------+--> ( Cancel Ticket & Request Refund )                 |
                         |                                                       |
                         |                                                       |
+--------------+         |                                                       |
| Railway Admin|---------+--> ( Manage Train Schedules & Fares )                 |
| (Primary)    |         |                                                       |
+--------------+         +-------------------------------------------------------+
```

| Part | Type | Connected Tasks |
|---|---|---|
| **`Passenger`** | Primary Actor | Searches trains, logs in, books tickets, cancels tickets |
| **`Railway Admin`** | Primary Actor | Updates train schedules, routes, and ticket fares |
| **`Payment Gateway`** | Secondary Actor | External bank/UPI API running `Process Payment` |
| **`<<include>>`** | Mandatory Step | `Book Ticket` ---> `Authenticate User` & `Process Payment` |
| **`<<extend>>`** | Optional Add-On | `Apply Discount/Quota` ---> `Book Ticket` *(only if eligible)* |

---

### 4. Step-by-Step Walkthrough
1. **Search Trains:** Any `Passenger` browses train schedules and seat counts first.
2. **Book Ticket (`<<include>>`):** Tapping Book forces `Authenticate User` (login/OTP check) and calls `Process Payment` with the outside `Payment Gateway` before issuing a PNR!
3. **Apply Discount (`<<extend>>`):** If the user checks *"Senior Citizen / Student"*, the optional `Apply Discount/Quota` flow runs to lower the ticket fare.
4. **Cancel & Admin:** Passengers can run `Cancel Ticket`, while `Railway Admin` updates train timetables cleanly inside the same system!

---

### 5. Advantages & Limitations
- **Advantages:** Non-technical clients understand boundaries and actors immediately; turns directly into Scenarios, Sequence Diagrams, and QA tests (`Lecture 5`).
- **Limitations:** Does not show chronological step order or if/else branching—pair with Sequence or Activity diagrams!

---

### 6. Exam Memory Hook
- **4 Mandatory Items:** **System Box**, **Actors Outside**, **Ovals Inside**, **Dashed `<<include>>` & `<<extend>>`**.
- **Arrow Direction Trap (Don't Flip It!):**
  - `Book Ticket  ----<<include>>---->  Process Payment` (Always needed!)
  - `Apply Discount  ----<<extend>>---->  Book Ticket` (Optional extra points *to* base!)""",
        "examTip": "Draw the **System Boundary rectangle**, **Actors outside**, **Use Case ovals inside**, and check arrow directions on **`<<include>>` vs `<<extend>>`**!",
    },
    {
        "id": "se-16",
        "unitNumber": 2,
        "topics": ["UML Use Case, Sequence & Activity Diagrams"],
        "coreRelevance": 10,
        "primaryQuestion": "Draw and explain a UML Activity Diagram for a Library Management System.",
        "sources": [
            ("Summer 2026", "Q.5 OR (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
A **UML Activity Diagram** (`Lecture 5` & `SE MODEL.pdf` Table 5-4) works like a **smart flowchart** showing the exact step-by-step flow of actions from Start to Finish. Unlike a basic flowchart, Activity Diagrams also show **Yes/No decision guards (`[Yes]/[No]`)** AND **parallel tasks running at the exact same time** using **Fork and Join bars**!

---

### 2. Detailed Explanation: 5 Standard Shapes (`SE MODEL.pdf` Table 5-4)
1. **Start Node (Solid Black Circle `●`):** Where the whole workflow begins.
2. **Action Box (Rounded Rectangle):** One task step (`Scan Library Card`, `Search Book Catalog`).
3. **Decision Diamond (`◇`):** Checks a condition and splits paths using brackets (`[Valid Member]` vs. `[Invalid]`).
4. **Fork & Join Thick Bars (`==========`):**
   - **Fork Bar:** Splits 1 arrow into **2+ tasks running simultaneously** (e.g., *Update DB Stock* **AND** *Calculate Due Date + Print Receipt* at the same time!).
   - **Join Bar:** Waits for **all parallel branches to finish** before moving onward.
5. **End Node (Bullseye Circle `◎`):** Where the workflow stops cleanly.

---

### 3. Visual UML Activity Diagram: Library Management System

```text
                         (●) Start
                          |
                          v
             +--------------------------+
             | Member Scans Library Card |
             +------------+-------------+
                          |
                          v
                   /--------------\
                  / [Valid Member?] \---- [No] ---> [Show "Card Invalid / Fine Due"] ---> (◎) End
                  \----------------/
                          | [Yes]
                          v
             +--------------------------+
             |   Search Book in Catalog |
             +------------+-------------+
                          |
                          v
                   /--------------\
                  / [Book in Stock?]\---- [No] ---> [Offer Reserve Hold Option] ---> (◎) End
                  \----------------/
                          | [Yes]
                          v
             +--------------------------+
             |   Scan Book Barcode ID   |
             +------------+-------------+
                          |
                          v
       ===================+===================  <-- Fork Bar (Run Both Together!)
             |                         |
             v                         v
+-------------------------+   +--------------------------+
| Update Inventory Status |   | Calculate Due Date (+14d)|
|   (Status = Issued)     |   | & Email / Print Slip     |
+------------+------------+   +------------+-------------+
             |                             |
             +--------------+--------------+
                            v
       =======================================  <-- Join Bar (Wait for Both)
                            |
                            v
               +-------------------------+
               | Hand Over Book to Member|
               +------------+------------+
                            |
                            v
                          (◎) End
```

| Shape | What It Means | Example Here |
|---|---|---|
| **Black Dot `●` / Bullseye `◎`** | Start / End | Start checkout / Finish issue |
| **Rounded Box** | Single Action | `Scan Library Card`, `Search Book` |
| **Diamond `◇` + `[Bracket]`** | Decision | `[Valid Member?]`, `[Book in Stock?]` |
| **Thick Bar `========`** | Fork / Join Parallel Tasks | Update DB **+** Email/Print slip together |

---

### 4. Step-by-Step Walkthrough (Borrowing a Library Book)
1. **Check Card:** Starts at `●`, scans member ID card, and checks `[Valid Member?]`. Expired cards or unpaid fines exit early at `◎`.
2. **Check Stock:** Searches book catalog and checks `[Book in Stock?]`. Out-of-stock titles branch safely to placing a hold reservation.
3. **Parallel Work via Fork (`========`):** After scanning the book barcode, the system hits a **Fork Bar** doing two jobs at once so the student doesn't wait:
   - Updates database status to `Issued`.
   - Sets return date (+14 days) and emails/prints the checkout slip!
4. **Join & Finish:** The **Join Bar** ensures both tasks succeeded before handing the book over at End (`◎`).

---

### 5. Advantages & Limitations
- **Advantages:** Shows simultaneous parallel work cleanly where normal flowcharts fail; `[Yes]/[No]` brackets catch forgotten error paths early.
- **Limitations:** Does not show object classes or private methods (pair with Class & Sequence diagrams!).

---

### 6. Exam Memory Hook
- **5 Standard Shapes:** **Solid Dot** (Start) -> **Rounded Box** (Action) -> **Diamond** (Decision) -> **Thick Bar** (Fork/Join) -> **Bullseye** (End).
- **2 Marks Boosters:** Always put **`[Guard]` labels** on diamond arrows AND include one **Fork / Join parallel bar**!""",
        "examTip": "Use **Guard conditions `[Yes]/[No]`** on decision diamonds AND include a **Fork/Join parallel bar**!",
    },
    {
        "id": "se-17",
        "unitNumber": 3,
        "topics": ["Architectural Design Decisions"],
        "coreRelevance": 9,
        "primaryQuestion": "Discuss the key Architectural Design Decisions in software engineering.",
        "sources": [
            ("Winter 2025", "Q.3 OR (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Architectural Design Decisions** (Sommerville `Lecture 6`, Slides 11–16) are the **big early choices** software architects make about how to split a program into major pieces, how those pieces run across computers, and how they talk to each other. Because architecture shapes speed, security, safety, and ease of updates, changing a bad architectural decision later is very expensive!

---

### 2. Detailed Explanation

#### Sommerville's 8 Key Architectural Questions (`Lecture 6` Slide 12)
Before writing detailed code, architects decide:
1. **Can we reuse an existing design template?** (Is there a generic domain architecture like E-Commerce or Banking we can build upon?)
2. **Where will the system run (`Distribution`)?** (All on 1 PC, standard **Client–Server**, or spread across cloud servers?)
3. **Which Architectural Styles fit best?** (Pick **Layered**, **MVC**, **Client–Server**, **Repository**, or **Pipe-and-Filter**?)
4. **How will the whole system be structured?** (Clear static layers vs. active runtime tasks.)
5. **How big should modules be (`Decomposition`)?** (Few giant fast pieces vs. many small replaceable parts?)
6. **How will modules pass control?** (Top-down method calls vs. event-driven broadcasts?)
7. **How will we check/test the architecture early?** (Review against real scenarios before coding!)
8. **How should we draw and document it?** (Using clear multi-perspective diagrams like Kruchten's **4+1 Views**.)

#### How Architecture Choices Affect System Qualities (`Lecture 6` Slide 14)
| Quality Wanted | Smart Architecture Choice | Why It Works |
|---|---|---|
| **High Speed (`Performance`)** | Use **large grouped parts** on same server | Cuts down slow network messages between tiny parts! |
| **Strong Security** | Use a **Layered design** keeping secrets in **inner layers** | Forces every request through security checks first |
| **High Safety** | Isolate safety logic inside **a few tiny dedicated modules** | Easier to test 100% thoroughly without unrelated bugs |
| **Always Up (`Availability`)** | Add **backup duplicate servers** & failover | If Server 1 crashes, Server 2 takes over instantly |
| **Easy Updates (`Maintainability`)** | Use **small, separate, swappable modules** | Fix or upgrade one module without touching others |

---

### 3. Visual Kruchten "4 + 1" View Model (`Lecture 6` Slide 16)

```text
+---------------------------+        +---------------------------+
| 1. LOGICAL VIEW           |        | 3. DEVELOPMENT VIEW       |
| Main Object Classes       |        | Code Folders & Packages   |
+-------------+-------------+        +-------------+-------------+
              \                                    /
               v                                  v
            +----------------------------------------+
            |    +1. USE CASES / SCENARIOS           |
            |   Tests & Connects All 4 Views!        |
            +----------------------------------------+
               ^                                  ^
              /                                    \
+-------------+-------------+        +-------------+-------------+
| 2. PROCESS VIEW           |        | 4. PHYSICAL VIEW          |
| Running Threads & Tasks   |        | Real Servers & Cloud Nodes|
+---------------------------+        +---------------------------+
```

---

### 4. Step-by-Step Worked Example (Ride-Hailing Cloud Backend)
1. **Pattern & Reuse:** Architects pick a hybrid **Layered + Client–Server** design (API Gateway -> Services -> Database).
2. **Speed vs. Easy Updates Trade-off:** Driver GPS matching needs millisecond speed (**Performance**), so GPS matching runs in one fast grouped in-memory service, while Coupons, Receipts, and Support stay split into **small swappable services** (**Maintainability**).
3. **Security & Availability:** Credit card tokens sit behind **inner Layered firewalls**, and trip booking runs across **backup cloud zones** so crashes stay invisible!
4. **4+1 Docs:** Developers view Code Modules (`Dev`), DB admins view Classes (`Logical`), Ops teams view Cloud Servers (`Physical`), verified by *"Book a Ride"* Scenarios (`+1`).

---

### 5. Advantages & Realities
- **Benefits:** Prevents giant costly rewrites by catching slow bottlenecks and security flaws on paper early.
- **Reality Check:** Speed (big merged modules) fights Maintainability (tiny split modules)—great architects consciously balance trade-offs!

---

### 6. Exam Memory Hook
- **Sommerville's 6–8 Questions:** *Domain Reuse, Server Distribution, Architectural Style, Module Splitting, Control Flow, Evaluation & 4+1 Documentation*.
- **5 Trade-Off Rules:**
  - **Performance** -> Large grouped parts (fewer network calls).
  - **Security** -> Layered (secrets deep inside).
  - **Safety** -> Small isolated safety module.
  - **Availability** -> Backup redundancy.
  - **Maintainability** -> Small swappable modules.
- **4 + 1 Views:** *Logical, Process, Development, Physical + Scenarios*.""",
        "examTip": "Structure around **Sommerville's architectural questions** (Reuse, Distribution, Styles, Decomposition, Control, Non-functional Trade-offs) plus **4+1 views**.",
    },
    {
        "id": "se-18",
        "unitNumber": 4,
        "topics": ["Unit, Alpha & Beta Testing"],
        "coreRelevance": 10,
        "primaryQuestion": "Explain Alpha Testing and Beta Testing and highlight the differences between them.",
        "sources": [
            ("Winter 2025", "Q.2 OR (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Alpha Testing** and **Beta Testing** are the two pre-launch stages of **User Testing** (`Unit 4` / Sommerville). Even after programmers and QA finish lab testing, real users always find new bugs and confusing buttons! Companies first bring users into **Alpha Testing** inside their own controlled office, then ship to real-world **Beta Testing** outside before full public release.

---

### 2. Detailed Explanation

#### 1. Alpha Testing (Inside the Developer's Office)
- **What Happens:** Invited users (or internal testers acting as users) test the nearly ready app **at the developer's own site** under supervision (`Unit 4` Section A7).
- **Close Observation:** Engineers watch users click through screens, spotting confusing menus, crashes, and missing features with full debug logs right beside them!
- **Technique Used:** Uses both **White-box and Black-box** testing checks.

#### 2. Beta Testing (Out in the Real World)
- **What Happens:** A stable near-final release (**Beta build**) goes out to external customers or volunteer testers, who install and run it freely **on their own phones/offices** without developers watching!
- **Why Essential (`Unit 4`):** Lab test environments can *never* copy every cheap phone model, slow mobile 3G network, odd printer driver, or real user habit—Beta users uncover these real-world bugs and send crash reports/feedback back to developers!
- **Technique Used:** Strictly **Black-box** testing.

---

### 3. Visual Release Funnel & Comparison Table

```text
[QA Release Testing Done]
          |
          v
+----------------------------------+
| 1. ALPHA TESTING                 |
| Where: Developer Office / Lab    | ---> Watch users live & fix big UX bugs fast
| Who: Invited Users + Dev Team    |
+----------------+-----------------+
                 |
                 v
+----------------------------------+
| 2. BETA TESTING                  |
| Where: Real User Homes / Offices | ---> Catch phone, OS & network bugs via feedback
| Who: Outside Customers / Public  |
+----------------+-----------------+
                 |
                 v
+----------------------------------+
| 3. PUBLIC LAUNCH (FINAL RELEASE) |
+----------------------------------+
```

| Difference Point | Alpha Testing | Beta Testing |
|---|---|---|
| **Where It Runs** | **Developer's office / controlled lab** | **Customer's real home or workplace** |
| **Who Tests It** | Internal QA & invited users with dev team | External real users / public volunteers |
| **Method Used** | Both White-box & Black-box | **Black-box only** |
| **App Readiness** | Earlier build (may still miss small polish) | Almost finished (**Release Candidate**) |
| **Bug Fix Speed** | Fixed immediately on the spot with logs | Reported over days/weeks via feedback tickets |
| **Test Environment** | Controlled office PCs & Wi-Fi | Unpredictable real phones, networks & habits |

---

### 4. Step-by-Step Worked Example (Android Chat App Launch)
1. **Alpha Stage (2 Weeks):** The app team invites 15 office employees and test users to try their new chat backup feature inside the company lab. Watching them reveals users miss a hidden *"Save Key"* button—devs fix it in 2 days!
2. **Beta Stage (4 Weeks):** The team posts the build on **Google Play Beta** to 5,000 outside volunteers. Crash reports quickly uncover a voice-note crash happening only on older Android 11 phones over weak mobile data—a real bug invisible on office Wi-Fi! Engineers patch it before Day 1 launch!

---

### 5. Advantages & Disadvantages
- **Alpha Pros/Cons:** *Pro:* Private, fast live fixes, zero public bad reviews; *Con:* Office labs hide weird real-world hardware/network bugs.
- **Beta Pros/Cons:** *Pro:* Real stress test across thousands of real devices cheaply; *Con:* Very buggy Betas hurt brand trust and volunteer bug reports can be unclear.
- **Uses:** Google Play Open/Closed Beta tracks, Game Early Access Betas, Android OS Developer Previews.

---

### 6. Exam Memory Hook
- **Simple One-Liner:** **Alpha = Developer's Lab (Guided)** vs **Beta = User's Real World (Unguided)**.
- **Order:** Development Test -> Release Test -> **Alpha Test** -> **Beta Test** -> Final Launch!
- **Why Both Needed:** Office labs *never* match real customer networks, old devices, and daily habits!""",
        "examTip": "Contrast **Alpha (Developer Site + Guided Users)** vs **Beta (Real Customer Site + External Users)** in a clean 6-row table.",
    },
    {
        "id": "se-19",
        "unitNumber": 4,
        "topics": ["Fault-Tolerant Architectures"],
        "coreRelevance": 10,
        "primaryQuestion": "What is Fault-Tolerance? Explain different fault-tolerance techniques with suitable diagrams.",
        "sources": [
            ("Summer 2026", "Q.4 OR (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Fault Tolerance** (`Unit 4` B4 / Sommerville Ch. 11.3) means designing software and hardware so that **even if a bug or part breaks while the program is running, the system catches the mistake and keeps working safely without crashing!** Instead of only preventing bugs (*Fault Avoidance*) or finding bugs in testing (*Fault Detection*), Fault Tolerance lets critical systems like airplanes, trains, and medical devices survive surprises live!

---

### 2. Detailed Explanation: 4 Core Fault-Tolerance Techniques

1. **Protection Systems (Independent Safety Guard):**
   - A small, ultra-simple backup computer monitors the main system using its **own separate sensors** (e.g., emergency metro train brakes if a driver/system misses a red light, or Space Shuttle *"get you home"* backup).
   - Built solely to shut things down into a **safe state**, allowing super strict testing ($\text{POFOD} \le 0.001$).
2. **Self-Monitoring Architectures (Check Yourself With 2 Diverse Channels):**
   - Sends the exact same input to **two different parallel channels** (using different CPUs and different software code!) and compares both answers using a **Comparator**.
   - If answers match, output goes out; if they disagree, a fault triggers! For nonstop flight, planes like the **Airbus A340** run **5 self-checking computers (3 Primary + 2 Secondary)**—able to lose 4 computers and still fly safely!
3. **Triple Modular Redundancy (TMR) & N-Version Programming (Vote Out the Broken Copy):**
   - **TMR (Hardware):** 3 identical hardware units (`A1, A2, A3`) do the same math; a **Majority Voter** outputs what 2-out-of-3 agree on and ignores the broken one!
   - **N-Version Programming (Software Diversity):** At least **3 separate coding teams** (who do NOT talk to each other!) write 3 independent versions using **different languages** (`Ada`, `C++`, `Java`) and algorithms. All 3 run in parallel and vote on the right answer!
4. **Recovery Blocks (Savepoint + Backup Plans):**
   - Runs **Primary Code** and checks its answer with an **Acceptance Test**. If it looks wrong, **roll back to a saved checkpoint** and try **Backup Code #2**, then #3 sequentially! *(Uses only 1 CPU at a time—cheaper than parallel servers!)*

---

### 3. Visual Architecture Diagrams & Comparison Table

#### Diagram 1: Self-Monitoring (Dual Diverse Channels)
```text
                  +--> [ Channel 1 (CPU X / Lang A) ] --+
Input ---> [Splitter]                                   +--> [ Comparator ] ---> Safe Output + Fault Flag
                  +--> [ Channel 2 (CPU Y / Lang B) ] --+
```

#### Diagram 2: TMR / N-Version Programming (Majority Voting)
```text
                  +--> [ Version 1 (Team A - Java) ] --+
                  |                                    |
Input ------------+--> [ Version 2 (Team B - C++ ) ] --+--> [ Majority Voter ] ---> Agreed Winner!
                  |                                    |    (Ignores wrong 1)
                  +--> [ Version 3 (Team C - Ada ) ] --+
```

#### Diagram 3: Recovery Blocks (Checkpoint & Retry Backups)
```text
[Save Checkpoint] --> [Primary Code] --> <Acceptance Test OK?> --(Yes)--> [Done!]
                                                | (No!)
                                                v
                                  [Rollback to Checkpoint] --> [Try Backup Code 2] --> ...
```

| Technique | How It Works | Cost / CPUs | Best Used For |
|---|---|---|---|
| **Protection System** | Small separate safety watcher | Low–Med | Reactors, Metro emergency brakes |
| **Self-Monitoring (Dual)** | 2 diverse parallel paths + Comparator | High (2x per box) | Medical machines, **Airbus A340** |
| **TMR / N-Version** | **>= 3 diverse versions + Majority Vote** | **Very High** ($N$ teams) | Railway signals, Flight control |
| **Recovery Blocks** | Sequential try + Checkpoint Rollback | Low CPU (1 at a time) | Systems okay with tiny retry pause |

---

### 4. Step-by-Step Case Study (`Airbus A340` Flight Control — `Unit 4`)
1. **5 Self-Checking Computers:** Airbus A340 flies with **3 Primary + 2 Secondary** self-checking computers, each holding two diverse channels + a comparator.
2. **Maximum Diversity:** Primary and Secondary units use **different CPUs**, **different chip makers**, **different programming languages**, and **independent teams**—so one bug cannot crash everything!
3. **Live Failover:** If Computer #1's channels disagree, hardware filters switch it off cleanly and take control output from Computer #2—allowing **up to 4 computers to fail** with zero loss of control over 15+ years!

---

### 5. Advantages & Disadvantages
- **Advantages:** Keeps critical machines alive smoothly even when parts fail mid-flight; combining 3 truly independent channels slashes failure odds massively.
- **Disadvantages:** Hiring 3 independent teams to build separate code in different languages triples development cost—and if the original SRS itself was unclear, all 3 teams can still repeat the same mistake!

---

### 6. Exam Memory Hook
- **Fault Tolerance = Survive bugs live at runtime!**
- **4 Techniques:** **(1) Protection System**, **(2) Self-Monitoring (Airbus A340)**, **(3) TMR / N-Version (Vote)**, **(4) Recovery Blocks (Checkpoint + Rollback)**.
- **Software Diversity Means:** Separate **Teams + Languages + Tools + Algorithms**!""",
        "examTip": "Draw both **TMR / N-Version (Parallel Majority Voter)** and **Recovery Blocks (Checkpoint + Acceptance Test Rollback)**, plus the **Airbus A340** case study!",
    },
    {
        "id": "se-20",
        "unitNumber": 5,
        "topics": ["Motivating People & Teamwork"],
        "coreRelevance": 8,
        "primaryQuestion": "How can you motivate people involved in a software project? Discuss key points.",
        "sources": [
            ("Winter 2025", "Q.2 (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Motivating people in a software project** (Sommerville Ch. 22, *Managing People*) means setting up healthy work habits, fair credit, technical freedom, and growth opportunities so developers and testers stay excited, creative, and loyal. Because writing software takes brainpower—not mechanical assembly—unhappy engineers either produce messy code or leave the project (`Project Risk`)!

---

### 2. Detailed Explanation

#### Maslow's Hierarchy of Human Needs (Applied to Software Teams — Sommerville)
People stay motivated when their needs are met from bottom to top:
1. **Basic & Safety Needs (Salary & Job Security):** Fair pay, comfortable desk/laptop, and healthy hours (no constant weekend overtime!). Good salary stops complaints, though extra pay alone won't create passion once bills are covered.
2. **Social Needs (Friendly Team):** Warm team spirit, helpful coworkers, pair coding, and feeling safe to ask questions without mockery.
3. **Esteem Needs (Respect & Credit):** Being thanked openly for clever solutions, giving developers ownership over technical decisions, and promotions.
4. **Self-Realization (Growth & Mastery — Top Motivator!):** Learning new AI/cloud skills, solving hard interesting problems, and seeing real users love what you built!

#### 3 Personality Types (Sommerville)
Good managers notice not everyone wants the exact same reward:
- **Task-Oriented People:** Love interesting technical challenges and building clean code (motivate with cool R&D work & freedom!).
- **Self-Oriented People:** Focus on personal career growth, titles, and bonuses (tie clear promotions/pay directly to project goals!).
- **Interaction-Oriented People:** Love teamwork, helping peers, and talking to users (great Scrum Masters, mentors, & UI coordinators!).

#### 7 Easy Everyday Keys for Managers
1. **Give Freedom on *"How"* (`Autonomy`):** Tell developers *what* problem needs solving, then trust them to design *how* without micromanaging!
2. **Stop Overtime Burnout:** Keep a steady sustainable speed so engineers stay sharp and happy.
3. **No Blame Hunts (`Psychological Safety`):** Treat production bugs as chances to improve tests/processes—never yell at individuals!
4. **Support Skill Growth:** Pay for courses, workshops, and let staff rotate onto fresh modern tech stacks.
5. **Say Thank You Publicly:** Praise teammates openly during Sprint demos—give credit to coders, not only managers!
6. **Show Real Impact:** Share real happy customer stories so engineers know their work actually helps people.
7. **Give Fast Smooth Tools:** Fast laptops and clean CI tests save hours of daily annoyance!

---

### 3. Visual Maslow Pyramid & Personality Table

```text
                       /\
                      /  \  5. Self-Realization (Learn New Tech, Big Impact)
                     /----\
                    /      \  4. Esteem (Respect, Ownership, Credit)
                   /--------\
                  /          \  3. Social (Friendly Team, Open Talk)
                 /------------\
                /              \  2. Safety (Job Security, Healthy Hours)
               /----------------\
              /                  \  1. Basic (Fair Pay, Good Tools)
             +--------------------+
```

| Personality Type | What Drives Them Most | Best Managerial Action |
|---|---|---|
| **Task-Oriented** | Solving cool tech puzzles & quality craft | Give challenging architecture & freedom |
| **Self-Oriented** | Promotions, bonuses & personal success | Set clear KPI goals & pay/title rewards |
| **Interaction-Oriented** | Helping teammates & happy collaboration | Assign mentoring, pairing & client demos |

---

### 4. Step-by-Step Real-Life Fix Example
A 7-developer team maintaining an old banking site keeps losing staff:
1. **Spot the Cause:** Devs feel bored fixing old JSP code (`Self-Realization blocked`) and get blamed loudly whenever servers crash (`Safety broken`).
2. **Manager Changes Approach:** Switches crash reviews to **blameless fixes**, gives *"20% Learning Fridays"* to upgrade old code to REST APIs, lets senior devs pick frameworks freely, and praises bug-fixes in demos!
3. **Result:** Staff stop quitting and bug rates drop fast!

---

### 5. Advantages & Balance
- **Benefits:** Far cleaner software, happy coworkers who proactively catch bugs early, and much lower staff turnover!
- **Watch Out:** Remember personality mix—don't stick an *interaction-oriented* person completely alone in an isolated solo task for months!

---

### 6. Exam Memory Hook
- **Maslow's 5 Steps (Bottom -> Top):** **Basic (Pay) -> Safety -> Social -> Esteem (Respect) -> Self-Realization (Mastery/Growth)**.
- **3 Personalities (Sommerville):** **Task-oriented**, **Self-oriented**, **Interaction-oriented**.
- **Top 5 Manager Habits:** *Freedom (`Autonomy`), Healthy Pace (no burnout), Blameless Culture, Paid Upskilling, Public Praise*!""",
        "examTip": "Connect practical leadership tips (autonomy, credit, skill growth, blameless safety) directly to **Maslow's Hierarchy** and **Sommerville's 3 personality types**!",
    },
    {
        "id": "se-21",
        "unitNumber": 5,
        "topics": ["Software Quality & Standards"],
        "coreRelevance": 8,
        "primaryQuestion": "Discuss Software Standards and their role in software quality management.",
        "sources": [
            ("Winter 2025", "Q.3 OR (b)"),
        ],
        "solution": r"""### 1. Introduction / Definition
**Software Standards** (Sommerville Ch. 24, *Quality Management*) are **shared company or worldwide rules, templates, and working steps** that say *how software must be built* and *what clean finished code or documents must look like*. Without standards, every developer writes messy code in their own personal style—standards give **Software Quality Management (SQM)** an objective rulebook to check quality fairly!

---

### 2. Detailed Explanation

#### 2 Main Types of Software Standards (Sommerville)
1. **Product Standards (*What the Finished Work Looks Like*):**
   - Rules checking finished **files, code, and documents**:
     - **Coding Style Rules:** Variable naming conventions, max function size, required Javadoc comments, banning unsafe shortcuts (`MISRA-C` for cars).
     - **Documentation Rules:** **IEEE 830** format for SRS specs, standard UML diagram shapes.
     - **API & Data Rules:** Standard JSON error formats and security headers.
2. **Process Standards (*How Teams Build & Check Work*):**
   - Rules checking the **steps developers follow** while building software:
     - **Code Reviews & Testing:** Requiring peer review sign-offs (`>= 2 reviewers`), automated test pass gates before merging, Git branching rules.
     - **Worldwide Process Badges:** **ISO 9001** (quality system standard), **ISO/IEC 12207** (software lifecycle), and **CMMI** (Maturity Levels 1–5).

#### 3 Important Roles Standards Play in Quality Management (Sommerville)
1. **Save Past Lessons Automatically:** Good standards capture painful lessons from old failures (like banning unsafe memory functions) inside checklists so newcomers don't repeat old mistakes!
2. **Remove Opinion Arguments in Reviews:** Instead of reviewers arguing *"I like tabs vs spaces"*, standards turn code/SRS checks into clear **Pass / Fail** facts.
3. **Keep Teams Moving Smoothly When Staff Change:** When a developer leaves or joins mid-project, uniform folder structure, clean naming, and standard UML diagrams help the new person read and fix code in days!

*(Smart Tip from Sommerville: Good QA managers enforce essential standards—not useless busywork paperwork that wastes developers' time!)*

---

### 3. Visual Breakdown & Product vs. Process Table

```text
                    [ WORLDWIDE & TEAM FRAMEWORKS ]
                 ISO 9001 | ISO/IEC 25010 | CMMI 1-5
                                 |
            +--------------------+--------------------+
            |                                         |
            v                                         v
+--------------------------+              +--------------------------+
|    PRODUCT STANDARDS     |              |    PROCESS STANDARDS     |
| (Rules for Files/Code)   |              | (Rules for Team Steps)   |
+--------------------------+              +--------------------------+
| - Coding Style Guides    |              | - Peer Code Reviews      |
| - IEEE 830 SRS Layout    |              | - CI Automated Test Gates|
| - UML Diagram Rules      |              | - Git Config Management  |
| - JSON API Formats       |              | - Formal Inspections     |
+--------------------------+              +--------------------------+
```

| Point | Product Standards | Process Standards |
|---|---|---|
| **Checks What?** | **Finished things** (code, SRS docs, APIs) | **Steps & habits** followed to build & test |
| **Famous Examples** | Google Java Style, **IEEE 830 SRS**, JSON Schema | **ISO 9001**, **CMMI**, PR Review & CI Gate rules |
| **How Checked** | Auto style linters (`ESLint`, `Checkstyle`) | QA audits, GitHub branch rules, FTRs |
| **Main Gain** | Clean readable code & consistent docs | Reliable bug trapping & predictable quality |

---

### 4. Step-by-Step Worked Example (Modern CI/CD Setup)
1. **Product Standard:** Team sets Google Java Style + IEEE SRS Markdown templates. **Checkstyle / ESLint** runs inside VS Code/Android Studio automatically so formatting fixes itself in 1 click!
2. **Process Standard:** GitHub protects `main` with a 3-step rule: (1) Automated tests pass 100%, (2) 1 senior peer completes the review checklist (checks null errors & security), and (3) Security scanner shows 0 critical bugs before merging!

---

### 5. Advantages & Disadvantages
- **Advantages:** Catches unsafe code automatically, allows automated style tools (`linters`), lets new staff onboard fast, and **ISO 9001 / CMMI** wins big hospital/aviation contracts!
- **Disadvantages:** Heavy outdated paperwork standards slow Agile teams down if applied blindly without trimming useless forms.

---

### 6. Exam Memory Hook
- **2 Standard Types:** **Product Standards** (*what deliverables look like*) vs **Process Standards** (*how steps are done*).
- **3 Roles in SQM:** **Save Best Lessons**, **Objective Review Rules**, **Easy Staff Handover/Continuity**.
- **Named Badges to Cite:** **ISO 9001**, **ISO/IEC 25010**, **IEEE 830**, **CMMI (Levels 1–5)**.""",
        "examTip": "Split cleanly into **Product Standards** (coding style, IEEE SRS) vs **Process Standards** (reviews, ISO 9001, CMMI) and state all 3 roles in SQM!",
    },
    {
        "id": "se-22",
        "unitNumber": 5,
        "topics": ["Formal Technical Reviews & Inspections"],
        "coreRelevance": 9,
        "primaryQuestion": "Compare Formal Technical Reviews (FTR) and Software Inspections in software quality management.",
        "sources": [
            ("Summer 2026", "Q.5 OR (a)"),
        ],
        "solution": r"""### 1. Introduction / Definition
Both **Formal Technical Reviews (FTR)** (Pressman) and **Software Inspections** (Fagan & Sommerville `Unit 4` A2) are **static quality checks** where engineers read and check documents or code **by hand without running the program**! While both aim to catch bugs early before testing, an **FTR** is a **broader quality check and approval meeting** across designs or docs, whereas a **Software Inspection** is a **super-strict, checklist-driven, line-by-line bug hunt**!

---

### 2. Detailed Explanation

#### 1. Formal Technical Review (FTR — Pressman)
- **Main Goal:** Check overall technical quality, confirm everything matches the SRS and company standards, and vote whether to **Accept**, **Accept with Minor Edits**, or **Reject** the work!
- **Roles:** **Review Leader** (runs meeting), **Producer** (author), **Reviewers** (3–5 peers), **Recorder** (writes issues list).
- **Golden Pressman Rules:** Keep meetings under 2 hours, review the **work—never attack the author**, follow an agenda, don't try rewriting code during the meeting, and save a written **Issues List**!

#### 2. Software Inspection (Fagan & Sommerville `Unit 4` A2)
- **Main Goal:** Hunt down as many hidden code/design defects as possible line by line using strict **error checklists** (uninitialized variables, array bounds, memory leaks, infinite loops).
- **Why Inspections Help Testing So Much (`Unit 4` Slide/Notes A2):**
  1. **Works Before Code Even Compiles:** You can inspect SRS requirements or designs months before writing code!
  2. **Catches Multiple Bugs in 1 Pass (*No Error Masking*):** During live testing, crash #1 stops the app and hides bug #2 behind it! Static inspection reads *every single line*, catching 5 bugs at once!
  3. **Checks Code Style & Readability Too:** Catches messy maintainability issues that runtime tests ignore.
  4. **Clear Limit (`Unit 4`):** Neither FTR nor Inspections can check **runtime speed, crashes under user load, or usability**—so static checks and dynamic testing **complement** each other!
- **Strict 6-Stage Inspection Flow & Roles:** **Moderator** (controls pace), **Author**, **Reader** (reads & explains code aloud line-by-line!), **Inspectors**, **Scribe** — running **Plan -> Overview -> Solo Prep -> Inspection Meeting -> Fix Rework -> Follow-up**!

---

### 3. Visual Combined V&V Flow & Comparison Table

```text
[Requirements / Design / Source Code]
         |
         +---> [STATIC CHECKS: FTR & Software Inspections]  (Read by hand — no code execution; catches many bugs at once!)
         |
         +---> [DYNAMIC TESTING: Unit / Release / User Tests] (Runs live software — checks speed, load & real UI!)
```

| Point | Formal Technical Review (FTR) | Software Inspection (Fagan / Sommerville) |
|---|---|---|
| **Main Purpose** | Judge overall quality & vote **Accept / Reject** | Maximum **line-by-line bug hunting** using checklists |
| **Strictness** | Structured peer review meeting (<= 2 hrs) | **Strict 6-step formal audit** tracking defect counts |
| **Team Roles** | Review Leader, Producer, Peers, Recorder | **Moderator**, Author, **Reader** (reads aloud), Inspectors, Scribe |
| **Checklist Used** | General SRS match & standards checks | Detailed **code bug checklists** (nulls, loops, leaks) |
| **Used Mostly On** | Designs, Architecture, SRS docs, Test plans | Critical high-risk code modules, complex SRS specs |
| **Final Output** | *Accept / Minor Fix / Reject* + Issues List | Exact bug list, Defect Density metrics & Rework sign-off |

---

### 4. Step-by-Step Worked Example (Bank Money Transfer Feature)
1. **Before Coding (`FTR` on Design):** 4 teammates spend 90 minutes reviewing the *Fund Transfer Architecture Spec*, verify locking design matches bank rules, and vote *"Approve after adding duplicate-click guard"*.
2. **After Coding (`Formal Inspection`):** A **Moderator** shares the 200-line `FundTransfer.java` file + Java Bug Checklist two days early. In the meeting, a neutral **Reader** walks line-by-line while **Inspectors** spot 2 serious bugs (**missing negative amount check** & **unclosed DB commit on timeout**)—catching both in 1 hour before testing even begins!

---

### 5. Advantages & Disadvantages
- **Advantages:** Traps 60–80% of logic mistakes super early at low cost; finds multiple bugs in one pass (*zero error masking*); spreads clean coding habits across junior devs.
- **Disadvantages:** Strict Fagan Inspections take lots of people-hours, so reserve formal inspections for high-risk critical code and use lighter Pull Request reviews for routine screens. Also cannot test live speed/UI!

---

### 6. Exam Memory Hook
- **Both Are Static:** Neither runs the program—they read docs/code by hand and **pair with (never replace)** dynamic testing!
- **Main Difference:** **FTR** = broader milestone **quality/approval vote**; **Inspection** = **strict checklist line-by-line bug hunt** with a **Reader** reading aloud & **Moderator**!
- **Sommerville 3 Inspection Wins (`Unit 4`):** Works pre-execution, **No error masking**, Checks style/readability—**cannot test runtime speed**!""",
        "examTip": "Contrast **FTR (broader quality/design approval meeting)** vs **Inspection (strict checklist line-by-line bug hunt with Moderator/Reader/Scribe)** and cite Sommerville's **no error masking** advantage!",
    },
]
