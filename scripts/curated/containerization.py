"""Curated syllabus enhancements, groupings, and 7-mark exam-ready solutions for Containerization (MC03094071)."""

SUBJECT_META = {
    "slug": "containerization",
    "shortName": "Containerization",
    "accentColor": "#0284c7",
    "unitOverrides": {
        1: {
            "title": "Introduction to Containerization",
            "topics": [
                "Virtualization vs. Containerization",
                "Container Lifecycle",
                "Benefits of Containers",
                "Real-World Use Cases",
            ],
        },
        2: {
            "title": "Docker Basics",
            "topics": [
                "Docker Architecture",
                "Docker Images & Containers",
                "Docker Volumes",
                "Docker Networks",
                "Docker CLI Commands",
            ],
        },
        3: {
            "title": "Docker Compose",
            "topics": [
                "docker-compose.yml Structure",
                "Linking Services",
                "Environment Variables",
                "Compose Networking & Scaling",
            ],
        },
        4: {
            "title": "Container Orchestration (Kubernetes)",
            "topics": [
                "Kubernetes Architecture",
                "Pods, Services & Deployments",
                "ConfigMaps & Minikube",
                "Helm Package Manager",
            ],
        },
        5: {
            "title": "CI/CD and DevOps Integration",
            "topics": [
                "Containers in CI/CD Pipelines",
                "Container Security & Image Scanning",
                "Monitoring & Management Best Practices",
            ],
        },
    },
}

QUESTIONS = [
    {
        "id": "cont-01",
        "unitNumber": 1,
        "topics": ["Virtualization vs. Containerization"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain the concept of containerization. Differentiate between virtualization and containerization with examples.",
        "sources": [("Winter 2025", "Q.1 (a)")],
        "solution": r"""### 1. Introduction / Definition
**Containerization** is a simple, lightweight way to pack an application together with everything it needs to run—its code, libraries, tools, and settings—into one small, neat box called a **container**. Because everything lives inside that box, the app runs the exact same way on a laptop, a test computer, or a cloud server, completely solving the common problem: *"it works on my laptop, why did it break on the server?"*

---

### 2. Detailed Explanation
Normally, if you install two apps directly on one computer, their libraries or settings can clash. Both **Virtualization** and **Containerization** solve this problem, but in very different ways:

1. **How Traditional Virtualization Works (Virtual Machines / VMs):**
   - Virtualization uses a special software called a **Hypervisor** (like VMware, Hyper-V, VirtualBox, or KVM) to split one physical server into several fake computers.
   - Each **Virtual Machine (VM)** acts like a full computer and installs its **own full Guest OS** (like a whole copy of Windows or Linux). This takes gigabytes of space and wastes RAM.
2. **How Containerization Works (Shared OS Kernel):**
   - Containers **skip installing a second OS**. Instead, all containers share the main computer's **Host OS Kernel** (the core brain of the operating system).
   - Linux uses two simple built-in features to keep containers safe and separate: **Namespaces** (give each app its own private room for files and network) and **cgroups** (control how much CPU and RAM each app can use).
3. **4 Main Parts of Containerization:**
   - **Container Image:** A read-only template holding the app and its needed files.
   - **Container Runtime:** Small background software that runs containers (`containerd`, `runc`).
   - **Container Engine:** The main tool developers use to build and run containers (**Docker**, **Podman**).
   - **Container Orchestrator:** A manager that controls hundreds of containers across many servers (**Kubernetes**).
4. **How Containers Run (5 Simple Steps):**
   - Write the app and list what it needs inside a `Dockerfile`.
   - Build a clean Container Image from that file.
   - Upload the image to a storage hub like **Docker Hub**.
   - Download (pull) that image onto any server.
   - Run it—the container starts up in seconds!
5. **Fast Speed & Low Memory Use:** Because containers do not have to boot an entire OS, they take only megabytes (MB) of space instead of gigabytes (GB), and start in **1–2 seconds** instead of minutes.
6. **When VMs Are Still Better:** VMs are still useful when you need extra-strong hardware security walls or want to run completely different operating systems (like Windows Server and Ubuntu Linux) on one machine at the same time.

---

### 3. Visual / Structured Comparison

```text
   VIRTUALIZATION (Hypervisor / VMs)          CONTAINERIZATION (Container Engine)
+-------------------------------------+    +-------------------------------------+
|   App A    |   App B    |   App C   |    |   App A    |   App B    |   App C   |
|  Libs/Code |  Libs/Code | Libs/Code |    |  Libs/Code |  Libs/Code | Libs/Code |
|  Guest OS  |  Guest OS  |  Guest OS |    +-------------------------------------+
+-------------------------------------+    |  Container Engine (Docker/Podman)   |
|   Hypervisor (VMware / KVM / HV)    |    +-------------------------------------+
+-------------------------------------+    |           Host OS Kernel            |
|          Host OS / Hardware         |    +-------------------------------------+
+-------------------------------------+    |              Hardware               |
                                           +-------------------------------------+
```

| Feature | Virtualization (VMs) | Containerization (Containers) |
|---|---|---|
| **Operating System** | Needs a full separate **Guest OS** for every VM | **Shares the Host OS** kernel |
| **Start Time** | Slow (**minutes** to boot OS) | Very fast (**1–2 seconds**) |
| **Size & RAM Used** | Heavy (**GBs** of disk and RAM) | Light (**MBs** of disk and RAM) |
| **How Many Fit on 1 Server** | Few (5–15 VMs) | Many (50–100+ containers) |
| **Isolation / Safety** | Very strong (hardware-level separation) | Good (process-level via namespaces) |
| **Speed** | Slightly slower due to Hypervisor layer | Almost full native speed |
| **Real Examples** | VMware, VirtualBox, Hyper-V, KVM | Docker, Podman, Kubernetes |

---

### 4. Practical Working Examples
- **Virtualization Example:** An office IT team uses **VMware** on one physical server to run a **Windows billing system** and a **Linux HR system** side by side. Each VM gets its own OS and 8 GB of dedicated RAM.
- **Containerization Example:** A web team packs a **Node.js backend**, **NGINX website**, and **MongoDB database** into three small **Docker containers** on one Linux laptop. All three start in under 3 seconds and behave the exact same way on AWS cloud servers.

---

### 5. Advantages & Limitations
- **Advantages:** Runs the same everywhere, starts in seconds, saves RAM/disk space, fits more apps on one server, and makes CI/CD testing super easy.
- **Limitations:** Because all containers share one OS kernel, a serious OS kernel bug can affect every container on that host; also, data saved inside a container vanishes if removed unless attached to a Volume.

---

### 6. Exam Memory Hook
- **Simple Rule:** **VM = App + Tools + Full OS (Heavy, Minutes)** vs. **Container = App + Tools Only (Light, Seconds)**.
- **2 Linux Helpers:** **Namespaces** = private room (isolation); **cgroups** = speed/RAM limits.
- **4 Core Parts:** *Image -> Runtime (`containerd`) -> Engine (`Docker`) -> Manager (`Kubernetes`)*.
- Always draw the two side-by-side layer boxes in the exam!""",
        "examTip": "Draw the side-by-side stack diagram (**Guest OS** per VM vs **Shared Host Kernel** in Containers) and include at least 6 simple comparison points with real tool names.",
    },
    {
        "id": "cont-02",
        "unitNumber": 2,
        "topics": ["Docker Architecture"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain the architecture and key components of Docker.",
        "sources": [("Winter 2025", "Q.2 (a)")],
        "solution": r"""### 1. Introduction / Definition
**Docker** uses a simple **Client–Server design** to build, share, and run apps inside containers. In plain words, you type short commands into the **Docker Client** (your keyboard/terminal), and it sends those instructions over an API to a background worker service called the **Docker Daemon (`dockerd`)**, which actually builds images, downloads files, and runs containers.

---

### 2. Detailed Explanation
Docker divides the work cleanly across six easy-to-understand parts:

1. **Docker Client (`docker` CLI):**
   - The command window where developers type instructions like `docker build`, `docker pull`, or `docker run`.
   - The client does not run containers by itself—it just translates your typed command into a REST API message and hands it over to the Docker Daemon.
2. **Docker Daemon (`dockerd` / Docker Engine):**
   - The main background **"brain"** running on the computer.
   - It listens to requests from the Docker Client and does all the heavy work: building images, pulling images, starting/stopping containers, and setting up networks and storage volumes (using `containerd` and `runc` under the hood).
3. **Docker Host:**
   - The actual computer (laptop, Linux server, or cloud VM) where the Docker Daemon lives, stores downloaded images, and runs active containers.
4. **Docker Images:**
   - Read-only templates holding the app code, runtime (Python/Node), and needed files—built step-by-step from a `Dockerfile`.
5. **Docker Containers:**
   - Live, running copies of an image. You can start many containers from a single image, and each runs safely in its own private space.
6. **Docker Registry:**
   - An online or private storehouse for saving and sharing Docker images—just like **Google Play Store for containers** (e.g., **Docker Hub**, AWS ECR). You upload with `docker push` and download with `docker pull`.

---

### 3. Visual / Architecture Diagram & Component Table

```text
+--------------------+      REST API       +----------------------------------------+
|   Docker Client    | ==================> |              Docker Host               |
|   (docker CLI)     |                     |  +----------------------------------+  |
|                    |                     |  |      Docker Daemon (dockerd)     |  |
| - docker build     |                     |  |    (Background Brain/Manager)    |  |
| - docker pull      |                     |  +----------------+-----------------+  |
| - docker run       |                     |  |  Images        |   Containers    |  |
+--------------------+                     |  | [Ubuntu][NGINX]| [c1] [c2] [c3]  |  |
                                           |  +----------------+-----------------+  |
                                           +-------------------|--------------------+
                                                               | Pull / Push
                                                               v
                                           +----------------------------------------+
                                           |   Docker Registry (e.g., Docker Hub)   |
                                           |      [Ubuntu]   [NGINX]   [MySQL]      |
                                           +----------------------------------------+
```

| Part Name | Simple Meaning / Job | Everyday Example |
|---|---|---|
| **Docker Client** | Messenger where you type commands | `docker run -d nginx` |
| **Docker Daemon** | Background worker that obeys commands | `dockerd` service |
| **Docker Host** | The PC/server running Docker | Your laptop or AWS server |
| **Docker Image** | Read-only ready template | `ubuntu:22.04`, `nginx` |
| **Docker Container** | Live running app copy | Running NGINX website |
| **Docker Registry** | Online storage shop for images | Docker Hub |

---

### 4. Step-by-Step Working (`Build -> Pull -> Run`)
1. **Build (`docker build`):** You type `docker build -t myapp:1.0 .`. The Client asks `dockerd` to read your `Dockerfile` and pack your code into an Image on the Docker Host.
2. **Pull (`docker pull`):** You type `docker pull nginx`. If `nginx` is not already saved on your Host, `dockerd` goes to **Docker Hub (Registry)** and downloads it.
3. **Run (`docker run`):** You type `docker run -d -p 80:80 nginx`. `dockerd` grabs the `nginx` image, creates a container, hooks up port `80`, and starts the website right away.

---

### 5. Advantages & Applications
- **Remote Control:** One Docker Client on your laptop can safely control a Docker Daemon running on a cloud server over the network.
- **Easy Team Sharing:** One teammate pushes an image to Docker Hub, and everyone else pulls the exact same setup in seconds.
- **Where It Is Used:** Running web servers (NGINX), databases (MySQL, MongoDB), background workers, and automated test servers.

---

### 6. Exam Memory Hook
- **3-Part Flow:** **Client** (types command) -> **Daemon on Host** (builds/runs) <-> **Registry** (stores/shares images).
- **6 Parts to Name:** *Client, Daemon, Host, Images, Containers, Registry*.
- **3 Main Actions:** **Build** (`docker build`), **Pull** (`docker pull`), **Run** (`docker run`).
- Think of Registry as an **App Store for Docker Images**!""",
        "examTip": "Draw the 3-block **Client -> Docker Host (Daemon + Images + Containers) <-> Registry** diagram and explain **Build, Pull, and Run** cleanly.",
    },
    {
        "id": "cont-03",
        "unitNumber": 2,
        "topics": ["Docker Images & Containers", "Docker CLI Commands"],
        "coreRelevance": 13,
        "primaryQuestion": "What are Docker images and containers? Write commands to create, run, and manage Docker containers.",
        "sources": [("Winter 2025", "Q.2 (b)")],
        "solution": r"""### 1. Introduction / Definition
A **Docker Image** is a fixed, read-only template (snapshot) that holds everything an app needs—code, language runtime, libraries, and settings. A **Docker Container** is a live, running app created from that image. In short: **Image = Recipe/Blueprint**, while **Container = Actual Cooked Meal/Running House**.

---

### 2. Detailed Explanation
Knowing how Images and Containers connect makes using Docker commands very easy:

1. **Docker Images Are Built in Layers:**
   - A `Dockerfile` builds an image line by line, stacking read-only layers on top of each other: *Base OS (Ubuntu/Alpine) -> Language (Node/Python) -> Your Code -> Start Command*.
   - Because image layers cannot be edited, multiple containers can safely share the same base layers on disk without copying files repeatedly.
2. **Thin Writable Top Layer inside Containers:**
   - When you start a container from an image, Docker puts one thin **writable layer** on top. New logs or temporary files live in this top layer without touching the original image.
3. **Simple OOP Analogy:**
   - A **Docker Image** is like a **Class** in Java/Python (a static plan), while **Docker Containers** are **Objects** created from that class—you can launch 1 or 50 containers from one image!
4. **Creating vs. Running (`create` vs `run`):**
   - `docker create` builds the container box and sets up its files, but keeps it turned **OFF**.
   - `docker run` does **three jobs in one step**: pulls the image (if missing), creates the container, and starts running it right away.
5. **Background vs. Interactive Mode (`-d` vs `-it`):**
   - Use `-d` (**detached**) for web servers/databases that keep running silently in the background.
   - Use `-it` (**interactive**) when you want a terminal shell inside the container to type commands.
6. **Port Mapping (`-p`) & Live Debugging (`logs`, `exec`):**
   - Containers are sealed off by default; `-p 8080:80` connects your computer's port `8080` to container port `80`. You can check output with `docker logs` or step inside with `docker exec`.

---

### 3. Image vs. Container & Essential Commands

| Feature | Docker Image | Docker Container |
|---|---|---|
| **What Is It?** | Read-only static template / blueprint | Active, running instance of an image |
| **Can You Edit It Directly?** | No (read-only) | Yes (has a thin writable top layer) |
| **Where Does It Come From?** | `Dockerfile` or Docker Hub | Created from an Image |
| **Common Commands** | `pull`, `build`, `images`, `rmi` | `create`, `run`, `start`, `stop`, `rm` |

```bash
# --- 1. Working with Images ---
docker pull nginx:latest                   # Download image from Docker Hub
docker build -t myapp:1.0 .                # Build image from local Dockerfile
docker images                              # List all downloaded/built images
docker rmi nginx:latest                    # Delete an image

# --- 2. Creating & Running Containers ---
docker create --name web1 nginx            # Make container (stays stopped)
docker start web1                          # Turn ON a created/stopped container
docker run -d -p 8080:80 --name web nginx  # Pull + Create + Run in background
docker run -it ubuntu:22.04 bash           # Run Ubuntu and open interactive shell

# --- 3. Checking, Debugging & Stopping Containers ---
docker ps                                  # Show currently running containers
docker ps -a                               # Show ALL containers (running + stopped)
docker logs -f web                         # Watch container console output/logs
docker exec -it web bash                   # Open a terminal inside a running container
docker pause web / docker unpause web      # Freeze / resume container temporarily
docker stop web                            # Turn OFF container cleanly
docker restart web                         # Restart container
docker rm web                              # Delete a stopped container (-f to force)
```

---

### 4. Step-by-Step Working Example
Let us start an NGINX web server locally in 4 easy commands:
1. **Download Image:** `docker pull nginx` grabs the read-only template from Docker Hub.
2. **Start Container:** `docker run -d --name my-web -p 8080:80 nginx` launches it in the background and opens port `8080`.
3. **Check & View:** `docker ps` shows `my-web` is `Up`, and opening `http://localhost:8080` shows the live NGINX page! `docker logs my-web` shows visitor logs.
4. **Clean Up:** `docker stop my-web` turns it off, and `docker rm my-web` removes the stopped container.

---

### 5. Advantages & Best Practices
- **Saves Disk Space:** Sharing read-only base layers avoids saving 10 copies of Linux for 10 containers.
- **Easy Version Rollback:** Tagging images (`myapp:1.0`, `myapp:1.1`) makes going back to an older working version instant.
- **Best Practice:** Remember to clean unused clutter using `docker system prune`, and attach a **Docker Volume** if you need database data to survive `docker rm`.

---

### 6. Exam Memory Hook
- **Image = Class (Blueprint, Read-only)**; **Container = Object (Running copy, Writable)**.
- **`docker run` Magic Shortcut:** **`run` = `pull` + `create` + `start`**.
- **Image Commands:** `pull`, `build -t`, `images`, `rmi` (note the **`i`** for image!).
- **Container Commands:** `create`, `run -d -p`, `ps -a`, `logs`, `exec -it`, `stop`, `rm`.""",
        "examTip": "Clearly state **Image (blueprint) vs Container (running instance)**, explain stacked read-only layers + top writable layer, and group CLI commands cleanly.",
    },
    {
        "id": "cont-04",
        "unitNumber": 4,
        "topics": ["Kubernetes Architecture"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain the concept of Kubernetes and describe its architecture.",
        "sources": [("Winter 2025", "Q.4 (a)")],
        "solution": r"""### 1. Introduction / Definition
**Kubernetes (K8s)** is a free, open-source **container manager** (originally created by Google) that automatically runs, scales, connects, and fixes containers across multiple servers. In plain words, when an app grows from 2 containers to 200 containers, doing everything by hand fails—Kubernetes acts as the **smart autopilot** that keeps your app healthy 24/7.

---

### 2. Detailed Explanation
Kubernetes follows a **Master–Worker (Boss–Worker)** cluster setup. The **Master Node (Control Plane)** makes all decisions, and **Worker Nodes** do the actual job of running your app containers:

#### A. Master Node (The Brain / Control Plane)
1. **kube-apiserver (Front Desk):**
   - The main doorway to Kubernetes. Every command you type (`kubectl`) and every message between cluster parts goes through the API Server first.
2. **etcd (Memory / Database):**
   - A safe key–value database that remembers everything about the cluster—which Pods should run, settings, and cluster health. **Only the API Server talks directly to `etcd`.**
3. **kube-scheduler (Seat Assigner):**
   - Watches for brand-new Pods that do not have a server yet and picks the best Worker Node for them based on free CPU and RAM.
4. **kube-controller-manager (Health Watcher):**
   - Runs nonstop background loops checking *"Is what is running right now matching what the user asked for?"* For example, if you asked for 3 copies and 1 crashes, it quickly tells the cluster to start a replacement.

#### B. Worker Nodes (Where Apps Actually Run)
5. **kubelet (Node Supervisor):**
   - A small helper agent sitting on every Worker Node. It takes orders from the Master's API Server and makes sure the node's containers stay alive and healthy.
6. **Container Runtime:**
   - The engine (`containerd`, `CRI-O`, or Docker) on each Worker Node that downloads images and runs the containers inside Pods.
7. **kube-proxy (Traffic Guide):**
   - Manages network rules on each Worker Node so requests reach the right Pod and traffic spreads evenly across running Pods.

---

### 3. Visual Architecture Diagram & Summary Table

```text
+-------------------------------------------------------------------+
|                   MASTER NODE (Control Plane)                     |
|  +-----------------+   +---------+   +-----------+   +---------+  |
|  |  kube-apiserver |<->|  etcd   |   |   kube-   |   |  kube-  |  |
|  |  (Front Desk)   |   |(Cluster |   | scheduler |   |controllr|  |
|  |                 |   | Memory) |   | (Assigns) |   | manager |  |
|  +--------+--------+   +---------+   +-----------+   +----+----+  |
+-----------|-----------------------------------------------|-------+
            |  All commands pass through API Server
   +--------+------------------------+
   v                                 v
+-------------------------------+ +-------------------------------+
|        WORKER NODE 1          | |        WORKER NODE 2          |
| [kubelet]      [kube-proxy]   | | [kubelet]      [kube-proxy]   |
| [Container Runtime:containerd]| | [Container Runtime:containerd]|
| +----------+   +----------+   | | +----------+   +----------+   |
| |  Pod 1   |   |  Pod 2   |   | | |  Pod 3   |   |  Pod 4   |   |
| +----------+   +----------+   | | +----------+   +----------+   |
+-------------------------------+ +-------------------------------+
```

| Part | Where It Lives | Simple Job Summary |
|---|---|---|
| **API Server** | Master Node | Main front gate handling all `kubectl` and internal messages |
| **etcd** | Master Node | Key–value store holding cluster truth and settings |
| **Scheduler** | Master Node | Picks which Worker Node has space to run a new Pod |
| **Controller Manager** | Master Node | Watches for crashes and keeps the desired number of Pods alive |
| **Kubelet** | Worker Node | Makes sure containers on its node keep running properly |
| **Container Runtime** | Worker Node | Pulls images and runs containers (`containerd` / Docker) |
| **Kube-Proxy** | Worker Node | Routes network traffic safely between Pods and Services |

---

### 4. Step-by-Step Working Example
Suppose you run `kubectl apply -f shop.yaml` asking Kubernetes for **3 copies** of your Shopping API:
1. `kubectl` sends your YAML file to the **API Server**, which saves *"Need 3 replicas"* inside **etcd**.
2. The **Controller Manager** notices 0 Pods exist yet and creates 3 Pod requests; the **Scheduler** places them onto Worker Node 1 and Worker Node 2.
3. Each node's **Kubelet** tells **containerd** to pull the image and start the containers, while **Kube-Proxy** connects network access.
4. Later, if Worker Node 2 suddenly loses power, the **Controller Manager** spots the missing Pods and starts replacements on a healthy node automatically!

---

### 5. Advantages of Kubernetes
- **Self-Healing:** Automatically restarts crashed containers and moves work off dead servers.
- **Auto-Scaling:** Adds more container copies automatically during traffic spikes (like festival sales) and reduces them at night to save money.
- **Zero-Downtime Updates:** Updates app versions one Pod at a time so users never see an error page.
- **Cloud Portability:** Runs the same YAML config on local Minikube, AWS EKS, Google GKE, and Azure AKS.

---

### 6. Exam Memory Hook
- **Master Node = 4 Parts:** **API Server** (Front Gate), **etcd** (Database), **Scheduler** (Placer), **Controller Manager** (Watcher).
- **Worker Node = 3 Parts + Pods:** **Kubelet** (Agent), **Kube-Proxy** (Network), **Container Runtime** (`containerd`).
- **One Golden Rule:** **Only API Server talks directly to `etcd`**—everyone else talks through the API Server.
- Remember K8s's top 4 powers: **Auto-place, Auto-scale, Self-heal, Zero-downtime update**.""",
        "examTip": "Draw the **Master Node (4 parts) <-> Worker Nodes (3 parts + Pods)** block diagram and explain each part in 1 simple sentence.",
    },
    {
        "id": "cont-05",
        "unitNumber": 4,
        "topics": ["Pods, Services & Deployments"],
        "coreRelevance": 12,
        "primaryQuestion": "What is Kubernetes? Explain Pod, Service, and Deployment in brief.",
        "sources": [("Winter 2025", "Q.4 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
**Kubernetes (K8s)** is a popular open-source system created by Google to run, scale, and manage containerized apps automatically across many servers. Rather than dealing with raw containers one by one, Kubernetes groups your work into three simple building blocks: **Pod** (the smallest wrapper holding containers), **Service** (a steady network address), and **Deployment** (the automated manager that scales and updates Pods).

---

### 2. Detailed Explanation of the 3 Core Objects

#### 1. Pod (Smallest Running Unit)
- A **Pod** is the smallest thing you can create in Kubernetes. It wraps **one main container** (or two tightly linked helper containers, like an app + log collector).
- **Shared Network & Disk:** Containers inside the same Pod share one **IP address** and can talk to each other using `localhost`, and can share the same storage folder.
- **Short-Lived (Temporary):** Pods are not meant to last forever—if a Pod crashes, Kubernetes throws it away and builds a fresh Pod with a **brand-new IP address**.

#### 2. Service (Steady Address & Traffic Splitter)
- Because Pod IPs keep changing whenever Pods restart, other parts of your app cannot rely on Pod IPs directly. A **Service** solves this by providing **one permanent IP address and DNS name** that points to a group of matching Pods (using labels like `app: my-app`).
- **4 Types of Kubernetes Services:**
  - **`ClusterIP` (Default):** Reachable *only inside* the cluster (great for databases/internal APIs).
  - **`NodePort`:** Opens a fixed port (`30000–32767`) on every server so outside users can test the app.
  - **`LoadBalancer`:** Creates a real cloud load balancer (AWS/GCP) with a public IP for live websites.
  - **`ExternalName`:** Connects your Pod cleanly to an outside website/database domain name.

#### 3. Deployment (Manager for Scaling, Fixing & Updating)
- A **Deployment** is the manager where you write what you want in YAML (for example, *"Keep 3 copies of nginx:1.25 running at all times"*), and Kubernetes handles the rest via a helper called a **ReplicaSet**.
- **What Deployment Gives You:**
  - **Easy Scaling:** Change `replicas: 3` to `10` to handle heavy load instantly.
  - **Self-Healing:** If any Pod crashes, the Deployment immediately makes a new one to maintain 3 copies.
  - **Smooth Updates & Quick Undo (`Rolling Update / Rollback`):** Replaces old Pods gradually with zero downtime, and lets you undo a bad update in one command (`kubectl rollout undo`).

---

### 3. Visual Hierarchy & YAML Example

```text
+-------------------------------+         +-------------------------------+
|    Deployment (app: my-app)   |         |     Service (my-app-svc)      |
|        replicas: 3            |         |   Steady IP & Port 80 Router  |
+---------------+---------------+         +---------------+---------------+
                | keeps 3 alive                           | splits traffic via label
        +-------+-------+                                 |
        v       v       v                                 v
     [Pod 1] [Pod 2] [Pod 3]  <---------------------------+
     (temporary IPs change on restart)
```

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: my-app
spec:
  replicas: 3
  selector:
    matchLabels:
      app: my-app
  template:
    metadata:
      labels:
        app: my-app
    spec:
      containers:
        - name: my-app
          image: nginx:1.25
          ports:
            - containerPort: 80
---
apiVersion: v1
kind: Service
metadata:
  name: my-app-svc
spec:
  type: NodePort
  selector:
    app: my-app
  ports:
    - port: 80
      targetPort: 80
```

---

### 4. Step-by-Step Working Example
1. You run `kubectl apply -f app.yaml`. The **Deployment** creates **3 NGINX Pods** tagged with `app: my-app`.
2. The **Service** (`my-app-svc`) looks for the label `app: my-app`, finds those 3 Pods, and splits incoming user visits evenly among them.
3. If `Pod 2` crashes, the **Deployment** replaces it automatically with a fresh Pod, and the **Service** sends traffic to the new healthy Pod seamlessly.

---

### 5. Advantages & Applications
- **No Broken Connections:** Frontend code simply calls `http://my-app-svc`—it never has to guess changing Pod IPs.
- **Zero-Downtime Releases:** Updates wait for new Pods to turn healthy before deleting old ones.
- **Applications:** E-commerce websites, REST APIs, mobile backends, and scalable SaaS platforms.

---

### 6. Exam Memory Hook
- **Pod** = *Smallest box* holding 1+ containers (temporary IP).
- **Service** = *Permanent door/address* (`ClusterIP`, `NodePort`, `LoadBalancer`, `ExternalName`) matching Pod labels.
- **Deployment** = *Boss* handling **Scaling, Self-Healing, Rolling Updates, and Rollbacks**.
- **Chain:** **Deployment -> ReplicaSet -> Pods <- Service (Traffic)**.""",
        "examTip": "Show how **Deployment manages Pods** while **Service routes traffic using labels (`app: my-app`)**, and list all 4 Service types.",
    },
    {
        "id": "cont-06",
        "unitNumber": 3,
        "topics": ["docker-compose.yml Structure", "Linking Services"],
        "coreRelevance": 12,
        "primaryQuestion": "Write a Docker Compose file for deploying a web application with a database.",
        "sources": [("Winter 2025", "Q.3 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
**Docker Compose** lets you launch and run a **Web Application together with its Database** using one clean YAML configuration file (`docker-compose.yml`). Instead of typing long separate `docker run` commands every day, one short command (`docker compose up -d`) starts both containers, wires up their private network, sets passwords, and connects safe data storage automatically.

---

### 2. Detailed Explanation of How the File Works
To connect a Web App (`web`) and Database (`mongo` or `mysql`) properly in `docker-compose.yml`, you configure six simple blocks:

1. **`services` (`web` & `mongo`):** Lists each container you want Docker to run as part of one app stack.
2. **`image` / `build`:** Tells Docker whether to download a ready image (like `node:18-alpine` and `mongo:7`) or build your own `Dockerfile` (`build: .`).
3. **`ports`:** Connects a host port to the container port (like `"3000:3000"`) so you can open the website in your browser.
4. **`environment`:** Passes passwords, usernames, and connection strings cleanly into the containers without hardcoding them inside app code.
5. **`depends_on` & Automatic Linking:** Makes sure the database starts *before* the web server. Best of all, Docker Compose automatically creates a private network where the web app connects to the database simply by using its **service name** (`mongo`) as the server address!
6. **`volumes` & `networks`:** Saves database records inside a permanent named volume (`mongo-data:/data/db`) so data stays safe even if containers restart, while keeping traffic inside a private `app-net` network.

---

### 3. Complete `docker-compose.yml` (Web App + MongoDB)

```yaml
version: "3.8"

services:
  web:
    image: node:18-alpine
    container_name: ecommerce-web
    working_dir: /app
    volumes:
      - .:/app
    ports:
      - "3000:3000"
    environment:
      PORT: 3000
      MONGO_URI: mongodb://admin:secret123@mongo:27017/shopdb?authSource=admin
    command: npm start
    depends_on:
      - mongo
    networks:
      - app-net
    restart: unless-stopped

  mongo:
    image: mongo:7
    container_name: ecommerce-mongo
    ports:
      - "27017:27017"
    environment:
      MONGO_INITDB_ROOT_USERNAME: admin
      MONGO_INITDB_ROOT_PASSWORD: secret123
    volumes:
      - mongo-data:/data/db
    networks:
      - app-net
    restart: unless-stopped

volumes:
  mongo-data:

networks:
  app-net:
    driver: bridge
```

---

### 4. Step-by-Step Deployment & Checking
```text
[Write docker-compose.yml] -> [Run: docker compose up -d] -> [Downloads node & mongo]
        -> [Creates network & volume] -> [Starts mongo first -> Starts web]
```
1. **Start everything:** Run `docker compose up -d`. Docker builds the `app-net` bridge network and `mongo-data` volume, turns on `mongo` first, and then starts `web`.
2. **Easy Connection:** Inside `MONGO_URI`, the web app connects to `@mongo:27017`—using the **service name `mongo`** instead of guessing IP numbers.
3. **Check & Stop:**
   ```bash
   docker compose ps              # Check both containers are running
   docker compose logs -f web     # Read website startup logs
   docker compose down            # Stop & remove containers (mongo-data stays safe!)
   ```

---

### 5. Advantages & Best Practices
- **Data Stays Safe:** Top-level `volumes` (`mongo-data`) protect database records across container restarts and updates.
- **No IP Guessing:** Service names act automatically like web links inside Compose.
- **Safety Tip:** Put real passwords inside a hidden `.env` file (`${MONGO_PASSWORD}`) instead of typing passwords directly into shared YAML files.

---

### 6. Exam Memory Hook
- **5 Must-Write YAML Keys:** `services`, `ports`, `environment`, `depends_on`, `volumes` (+ `networks`).
- **Golden Linking Trick:** Web connects to DB by typing the **service name** (`mongo` or `db`) as the hostname.
- Never forget to list the volume name (`mongo-data:`) again under top-level `volumes:` at the bottom of the file!
- `docker compose down` deletes containers, **NOT** named volumes (unless you pass `-v`).""",
        "examTip": "Write a complete clean `docker-compose.yml` containing **both services, `ports`, `environment`, `depends_on`, named `volumes`, and `networks`**, plus `up -d` / `down` commands.",
    },
    {
        "id": "cont-07",
        "unitNumber": 5,
        "topics": ["Containers in CI/CD Pipelines"],
        "coreRelevance": 12,
        "primaryQuestion": "What is CI/CD? Explain how containers help in CI/CD.",
        "sources": [("Winter 2025", "Q.5 (a)")],
        "solution": r"""### 1. Introduction / Definition
**CI/CD** stands for **Continuous Integration (CI)** and **Continuous Delivery / Continuous Deployment (CD)**. It is a set of automated practices that test, build, and deliver code changes to users quickly and safely. **Containers** help CI/CD by packing code and all needed tools into one uniform package, ensuring the app runs the exact same way in testing, staging, and live servers.

---

### 2. Detailed Explanation
Without containers, automated pipelines break often because build servers have the wrong Python/Node version or old messy files left over from yesterday's build. Containers solve this in six clear ways:

1. **Same Setup Everywhere ("Build Once, Run Anywhere"):**
   - The exact same Docker container image tested in CI is pushed to live production—no surprises from missing OS libraries or different software versions.
2. **Fresh Clean Build Computers (`Ephemeral Runners`):**
   - CI tools (GitHub Actions, Jenkins, GitLab CI) launch a clean container (e.g., `node:20`, `python:3.12`) just for one build job and delete it right after, so old builds never pollute new ones.
3. **One Ready-to-Ship Package:**
   - Instead of copying loose `.zip` or `.jar` files and manually installing packages on servers, CI creates one tagged Docker image (like `api:v2.4`) holding everything together.
4. **Instant Fake Databases for Real Testing:**
   - Pipelines can spin up a temporary PostgreSQL or Redis container in 2 seconds using Docker Compose to run realistic integration tests, then throw them away when finished.
5. **Faster Builds via Layer Caching:**
   - Docker remembers unchanged layers (like downloaded libraries), so re-building an image after a tiny 1-line code fix takes seconds instead of minutes.
6. **Smooth Updates & 1-Click Rollbacks:**
   - Tools like Kubernetes smoothly swap old containers for the new verified image tag (`v2.4`). If anything breaks in production, switching back simply runs the older tag (`v2.3`).

---

### 3. Visual Pipeline Architecture & Role Table

```text
[Developer Pushes Code to Git]
        |
        v
[CI Step 1: Fresh Build Container] --> Compile Code + Run Unit Tests
        |
        v
[CI Step 2: Compose / Test Containers] --> Run Real DB Integration Tests
        |
        v
[CI Step 3: docker build + Trivy Scan] --> Save Image to Docker Hub / Registry
        |
        v
[CD Step 4: Deploy to Staging / Production (K8s)] --> Smooth Rollout or Fast Undo
```

| CI/CD Step | Old Manual Headache | How Containers Fix It |
|---|---|---|
| **Build** | Missing compilers or messy build PC | Fresh container with exact tools needed |
| **Test** | Hard to test against real DB/Redis | Spin up throwaway DB containers in 2 sec |
| **Package** | Messy `.zip` files + manual setup | One clean versioned Docker image |
| **Security Scan** | Unknown buggy OS libraries | Scan image automatically with **Trivy** |
| **Deploy & Undo** | Slow server scripts, risky fixes | Fast Kubernetes update & instant rollback |

---

### 4. Step-by-Step Working Example (GitHub Actions + Docker)
1. A developer pushes code to the `main` branch.
2. **GitHub Actions** opens a fresh container runner, runs automated tests, and builds the image: `docker build -t myorg/app:v2 .`.
3. A security scanner (**Trivy**) checks the image for known bugs and uploads it to a Registry.
4. The **CD step** updates Kubernetes (`kubectl set image ...`) to swap live pods to `myorg/app:v2` with zero downtime!

---

### 5. Advantages & Challenges
- **Advantages:** Much faster software releases, fewer *"worked on my PC"* bugs, clean automated DB tests, and instant rollback to older image tags if a release fails.
- **Challenges:** Need to keep base images small for speed, protect registry login passwords with CI Secrets, and scan images regularly for security bugs.

---

### 6. Exam Memory Hook
- **CI** = Auto build + auto test on every code push. **CD** = Auto release/deploy to servers.
- **4 Big Wins from Containers:** *Same everywhere, Clean fresh runners, 1 neat image package, Fast rollback by tag*.
- Draw the **5-box arrow line**: `Git Push -> Build/Test Container -> Build & Scan Image -> Registry -> K8s Deploy`.""",
        "examTip": "Define both **CI and CD** in simple words, draw the 5-stage containerized flow diagram, and mention **same setup everywhere** + **easy tag rollbacks**.",
    },
    {
        "id": "cont-08",
        "unitNumber": 1,
        "topics": ["Container Lifecycle", "Benefits of Containers", "Real-World Use Cases"],
        "coreRelevance": 11,
        "primaryQuestion": "Describe the container lifecycle. What are the benefits of containerization?",
        "sources": [("Winter 2025", "Q.1 (b)")],
        "solution": r"""### 1. Introduction / Definition
The **Container Lifecycle** shows the exact life stages a container passes through from the moment it is created from an image until it is permanently deleted: **Created -> Running -> Paused / Stopped -> Deleted**. Knowing these five stages helps you control server memory, pause work safely, check logs, and clean up old files properly.

---

### 2. Detailed Explanation: 5 Stages of the Container Lifecycle

1. **Created (`docker create`):**
   - **What happens:** Docker builds the container box, sets up its folders and settings from an Image, **but does not start the app yet**.
   - **Next step:** Moves to *Running* with `docker start` (or skip straight here using `docker run`, which runs `create + start` together).
2. **Running (`docker start` / `docker run`):**
   - **What happens:** The app inside the container is turned **ON**, actively answering requests and using CPU and RAM.
   - **Next step:** You can freeze it (`docker pause`) or shut it down cleanly (`docker stop`).
3. **Paused (`docker pause`):**
   - **What happens:** Every process inside the container is **frozen right in place** (like pressing Pause on a video). It stays in RAM, does no CPU work, and ignores new requests until you run `docker unpause`.
4. **Stopped / Exited (`docker stop` / `docker kill`):**
   - **What happens:** The running app shuts down completely, freeing all CPU and RAM—**however**, the container's saved files, logs, and settings stay safely on disk. You can turn it back ON anytime with `docker start` or delete it with `docker rm`.
5. **Deleted (`docker rm`):**
   - **What happens:** The container and all files created inside it are **permanently erased** from disk (only external **Volumes** stay safe unless `-v` is used). After deletion, you must make a fresh container from the image.

---

### 3. Visual Lifecycle Diagram & 10 Benefits Table

```text
                       (docker run = create + start)
  [Docker Image] ------------------------------------------+
         |                                                 |
   (docker create)                                         v
         v                                           +-----------+
   +-----------+   (docker start)                    |  Running  | <---(docker unpause)---+
   |  Created  | ----------------------------------> |   (ON)    |                        |
   +-----------+                                     +-----+-----+ ---(docker pause)---> +--------+
         |                                                 |                             | Paused |
         |                                           (docker stop / exit)                +--------+
         |                                                 v
         |                                           +-----------+
         |                                           |  Stopped  | ---(docker start)---> [Running]
         |                                           +-----+-----+
         |                                                 |
         +-----------------(docker rm)---------------------+
                               |
                               v
                         +-----------+
                         |  Deleted  | (Gone Forever)
                         +-----------+
```

#### 10 Easy-to-Remember Benefits of Containerization
| Benefit | Simple Meaning |
|---|---|
| **1. Runs Anywhere (Portability)** | Works the exact same on laptop, test server, and AWS/GCP cloud |
| **2. Very Light Size** | Shares host OS kernel—takes MBs instead of giant GB VM files |
| **3. Fast Boot Speed** | Starts in 1–2 seconds, great for handling sudden traffic rushes |
| **4. Clean Separation (Isolation)** | Apps don't break each other over Python/Java version clashes |
| **5. Same Setup Always** | Removes *"worked on my computer"* excuses between Dev and QA |
| **6. Saves Server Money** | Packs many more apps onto one server without wasting RAM |
| **7. Great for CI/CD** | Builds, tests, and ships code fast inside automated pipelines |
| **8. Built for Microservices** | Easy to split one huge app into small independent services |
| **9. Version Tracking & Undo** | Easy to save tagged versions (`v1`, `v2`) and undo bad updates |
| **10. Safer Permissions** | Keeps each app restricted to its own folders and CPU/RAM caps |

---

### 4. Step-by-Step CLI Trace
```bash
docker create --name demo nginx      # 1. Created (shows in `docker ps -a`, not running)
docker start demo                    # 2. Running (serving website on port 80)
docker pause demo                    # 3. Paused  (frozen in RAM temporarily)
docker unpause demo                  #    Back to Running
docker stop demo                     # 4. Stopped (RAM freed; files & logs kept)
docker rm demo                       # 5. Deleted (removed permanently)
```

---

### 5. Real-World Uses & One Important Warning
- **Where Used:** Microservices, automated CI/CD builds, cloud apps (Kubernetes), moving old legacy apps to cloud, and packaging AI/ML models.
- **Important Warning:** Deleting a container (`docker rm`) erases files stored inside it—so always attach a **Docker Volume** for databases like MySQL or MongoDB!

---

### 6. Exam Memory Hook
- **5 Stages:** `Create -> Start (Run) -> Pause/Unpause -> Stop -> Delete (rm)`.
- **Key Difference:** **Paused** = frozen in memory (`unpause`); **Stopped** = app shut down & RAM freed, logs still kept (`start` turns it back on).
- **Top Benefits Cheat Line:** Fast boot, Tiny size, Same everywhere, Saves server RAM, Easy scaling & rollbacks.""",
        "examTip": "Draw the 5-state diagram showing exact commands (`create`, `start`, `run`, `pause`, `stop`, `rm`) and write 8–10 crisp benefits in a neat table.",
    },
    {
        "id": "cont-09",
        "unitNumber": 2,
        "topics": ["Docker Volumes", "Docker Networks"],
        "coreRelevance": 11,
        "primaryQuestion": "Explain Docker volumes and networks, and demonstrate their usage with examples.",
        "sources": [("Winter 2025", "Q.2 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
**Docker Volumes** are safe, permanent storage folders managed outside a container so important data (like database records) does **not disappear** when a container stops or gets deleted. **Docker Networks** are virtual private connections that let containers talk safely to each other, to your computer, and to the internet.

---

### 2. Detailed Explanation

#### A. Docker Volumes (Saving Data Safely)
By default, files saved inside a container vanish forever the moment you run `docker rm`. Docker prevents data loss using three storage options:
1. **Named Volumes (Best for Databases):** Folders created and managed safely by Docker on your machine (under `/var/lib/docker/volumes/`). Very fast, easy to back up, and persists across container restarts.
2. **Bind Mounts:** Directly links any folder on your laptop (like `-v ./my-code:/app`) into a container—perfect during coding when you edit files locally and want changes to appear immediately inside the container.
3. **tmpfs Mounts:** Saves temporary files strictly in **RAM only** (never touches the hard drive)—handy for temporary secret tokens.
4. **Why Volumes Matter:** Data survives container upgrades, multiple containers can share one folder safely, and disk speed stays fast.

#### B. Docker Networks (How Containers Talk)
Docker includes four network drivers depending on how your containers need to talk:
1. **`bridge` (Default Driver):** Gives containers private IPs inside one computer. Best trick: on a **user-defined custom bridge network**, containers find each other automatically by **container name** (automatic DNS) instead of changing IP numbers!
2. **`host`:** Removes network walls so the container shares your host PC's exact network and ports (`--network host`) for top network speed.
3. **`overlay`:** Connects containers across **multiple separate server machines** safely (used in Docker Swarm and multi-server clusters).
4. **`none`:** Unplugs the container completely from all networks for maximum security.

---

### 3. Visual Network + Volume Flow & Reference Table

```text
+-------------------------------------------------------------------+
|               Custom Bridge Network: mongo-network                |
|                                                                   |
|  +-----------------------+  Calls "mongodb"  +-----------------+  |
|  | mongo-express (:8081) | ----------------> | mongodb (:27017)|  |
|  +-----------------------+   (auto DNS!)     +--------+--------+  |
+-------------------------------------------------------|-----------+
                                                        | Saves DB files
                                                        v
                                              [Volume: mongo-data]
                                             (Survives `docker rm`!)
```

| Storage / Network Type | Simple Description | Best Real-World Use |
|---|---|---|
| **Named Volume (`docker volume`)** | Managed by Docker; data lasts after deletion | Saving MongoDB, MySQL, Postgres data |
| **Bind Mount (`./src:/app`)** | Direct link to a laptop folder | Live code editing while building apps |
| **Custom Bridge Network** | Private single-host network + name lookup | Connecting web app to DB by name |
| **Host Network** | Shares host machine ports directly | High-speed monitoring tools / proxies |
| **Overlay Network** | Links containers across many servers | Multi-server cluster systems |
| **None Network** | No internet or LAN connection | High-security offline tasks |

---

### 4. Practical Working Examples

#### Example 1: Keeping Database Files Safe with a Named Volume
```bash
docker volume create mongo-data
docker volume ls
docker run -d --name my-mongo -v mongo-data:/data/db mongo
# Even if you delete my-mongo later, attaching mongo-data to a new container keeps all data!
```

#### Example 2: Connecting MongoDB & Mongo Express via a Custom Network
```bash
# 1. Create a private network
docker network create mongo-network

# 2. Start MongoDB on that network + attach persistent volume
docker run -d `
  --name mongodb `
  --network mongo-network `
  -p 27017:27017 `
  -v mongo-data:/data/db `
  -e MONGO_INITDB_ROOT_USERNAME=admin `
  -e MONGO_INITDB_ROOT_PASSWORD=secret `
  mongo

# 3. Start Mongo Express UI connecting simply using name "mongodb"
docker run -d `
  --name mongo-express `
  --network mongo-network `
  -p 8081:8081 `
  -e ME_CONFIG_MONGODB_ADMINUSERNAME=admin `
  -e ME_CONFIG_MONGODB_ADMINPASSWORD=secret `
  -e ME_CONFIG_MONGODB_SERVER=mongodb `
  mongo-express

# 4. Open http://localhost:8081 in your browser!
docker ps
```

---

### 5. Advantages & Best Practices
- **Better Security:** Keep databases on a private internal bridge network so outside internet traffic cannot touch them directly.
- **Easy App Upgrades:** Storing data in a separate Volume means you can throw away an old container, launch a newer database version, and point it straight to the same saved files.

---

### 6. Exam Memory Hook
- **Volumes = Safe Data Storage** (`docker volume create`, `ls`, `rm`, `-v name:/path`).
- **4 Network Types:** **Bridge** (1 PC default), **Host** (direct PC network), **Overlay** (many PCs), **None** (no network).
- **Custom Bridge Superpower:** Containers on the same custom bridge find each other simply by **container name** (`ME_CONFIG_MONGODB_SERVER=mongodb`)!""",
        "examTip": "Explain both **Volumes (Named vs Bind Mounts)** and **all 4 Network types (`bridge`, `host`, `overlay`, `none`)**, plus the clear **`mongo-network` + `mongodb` + `mongo-express`** commands.",
    },
    {
        "id": "cont-10",
        "unitNumber": 3,
        "topics": ["docker-compose.yml Structure"],
        "coreRelevance": 10,
        "primaryQuestion": "Define Docker Compose. What is the use of the docker-compose.yml file?",
        "sources": [("Winter 2025", "Q.3 (a)")],
        "solution": r"""### 1. Introduction / Definition
**Docker Compose** is a handy Docker tool built to set up and run **multi-container apps** (apps made of two or more containers working together) as one single project. Instead of remembering and typing five long `docker run` commands every time you start work, you list the whole setup inside one easy-to-read YAML file called **`docker-compose.yml`** and launch everything with just **one command (`docker compose up`)**.

---

### 2. Detailed Explanation: Why `docker-compose.yml` Is Used
Real apps rarely use only one container—a typical website needs a **Frontend**, a **Backend API**, a **Database (MySQL/MongoDB)**, and maybe **Redis**. The `docker-compose.yml` file acts as the master instruction sheet for that entire setup:

1. **Lists All Services Together (`services:`):** Defines every container in the app (web, db, cache) along with its image, ports, folders, and commands in one place.
2. **Easy Version Tracking in Git:** Because `docker-compose.yml` is just a plain text file, you save it inside Git with your code so every teammate runs the exact same setup.
3. **Automatic Private Network:** Running Compose builds a clean private network automatically where containers talk to each other using short **service names** (like `db`) instead of changing IP numbers.
4. **Controls Start Order (`depends_on:`):** Ensures critical backend containers (like `db`) boot up *before* the web server tries connecting to them.
5. **Keeps Settings & Storage Organized:** Centralizes passwords (`environment:`) and safe data storage (`volumes:`) cleanly without messy command-line flags.
6. **1-Command Control:** Start, view logs, check status, or shut down every container together using `up`, `ps`, `logs`, and `down`.

---

### 3. Visual Workflow & Key `docker-compose.yml` Sections

```text
[Write docker-compose.yml] -> [Run: docker compose up -d] -> [Pulls/Builds Images]
       -> [Creates Shared Network + Containers] -> [Links by Service Name] -> [App Ready!]
```

| YAML Section | Simple Job Inside `docker-compose.yml` |
|---|---|
| **`services`** | Names each container to run (e.g., `web`, `db`) |
| **`image` / `build`** | Ready image (`nginx`) or custom `Dockerfile` folder (`./web`) |
| **`ports`** | Opens ports (`"80:80"` maps computer port to container port) |
| **`environment` / `env_file`** | Sets passwords and config values inside the container |
| **`volumes`** | Connects permanent storage folders so data stays safe |
| **`depends_on`** | Starts helper services first (`web` waits for `db`) |
| **`command`** | Custom startup command (`["python", "app.py"]`) |

```bash
docker compose up -d        # Build, create network/volumes & start all containers
docker compose ps           # Show status of all services in this stack
docker compose logs -f      # Watch live logs from all containers
docker compose exec web sh  # Open a shell inside the 'web' container
docker compose down         # Stop and remove containers & networks cleanly
```

---

### 4. Practical Example (`docker-compose.yml`)
```yaml
version: "3.8"
services:
  web:
    image: nginx:alpine
    ports:
      - "80:80"
    depends_on:
      - db

  db:
    image: mysql:8
    environment:
      MYSQL_ROOT_PASSWORD: root
    volumes:
      - mysql-data:/var/lib/mysql

volumes:
  mysql-data:
```
Typing `docker compose up -d` starts `db` first with safe storage (`mysql-data`), starts `web`, connects both over a private network, and opens port `80`.

---

### 5. Advantages & Applications
- **Advantages:** Saves huge typing time, keeps every developer's laptop identical to testing servers, avoids messy port clashes, and scales services easily (`--scale`).
- **Applications:** Full-stack local development (MERN, Django + Postgres), automated integration testing in CI/CD, and easy one-command project demos.

---

### 6. Exam Memory Hook
- **Docker Compose = Multi-container runner on one machine** configured by **`docker-compose.yml`**.
- **7 Core Keys:** `services`, `image/build`, `ports`, `environment`, `volumes`, `depends_on`, `networks`.
- **1-Line Flow:** Write YAML -> `docker compose up -d` -> Auto Network + DNS Linking -> Clean down with `docker compose down`.
- Containers reach each other automatically using their **service name**!""",
        "examTip": "Define Docker Compose clearly, list the YAML keys table (`services`, `image/build`, `ports`, `volumes`, `environment`, `depends_on`), and include a clean working YAML.",
    },
    {
        "id": "cont-11",
        "unitNumber": 3,
        "topics": ["Environment Variables", "Compose Networking & Scaling"],
        "coreRelevance": 10,
        "primaryQuestion": "Describe the use of environment variables and networking in Docker Compose.",
        "sources": [("Winter 2025", "Q.3 (b)")],
        "solution": r"""### 1. Introduction / Definition
In **Docker Compose**, **environment variables** pass dynamic settings (like database passwords, port numbers, and debug modes) into containers from the outside, so you never have to hardcode secrets inside your code or rebuild images for dev vs. production. **Docker Compose networking** creates private virtual networks automatically so containers in your stack find and talk to each other safely by **service name**.

---

### 2. Detailed Explanation

#### A. 3 Ways to Pass Environment Variables in Compose
1. **Inline (`environment:` block):** Written right inside `docker-compose.yml` as simple `KEY: value` pairs (great for safe non-secret defaults like `DB_HOST: db` or `PORT: 5000`).
2. **Using a `.env` File (`${VARIABLE}`):** Compose automatically reads a hidden `.env` file in the same folder and fills in `${MYSQL_PASSWORD}` placeholders inside `docker-compose.yml`. This keeps real passwords safe out of Git!
3. **External `env_file:` Reference:** Loads an entire config file (`./dev.env` or `./prod.env`) straight into the container—handy when swapping dozens of settings between testing and live servers.
4. **Why Use Them:** Keeps passwords separate from code, makes the exact same YAML reusable everywhere, and avoids leaking secrets inside Docker images.

#### B. How Networking Works in Docker Compose
5. **Default Automatic Network:** Running `docker compose up` creates one private bridge network for your project automatically. Every container gets a private IP and automatically finds other services simply by typing their **service name** (e.g., `db`).
6. **Custom Named Networks (`networks:`):** Creating custom networks gives you control over drivers and separates different app layers cleanly.
7. **Splitting Public vs. Private Tiers (`frontend` & `backend`):** A middle `api` container can join *both* `frontend` and `backend` networks, while the `db` joins **only `backend` (`internal: true`)**—blocking public-facing NGINX from ever touching the database directly!

---

### 3. Visual 2-Tier Network Diagram & Comparison Table

```text
+---------------------------------------------------------------+
|                  Docker Compose Stack                         |
|                                                               |
|  [frontend network]             [backend network (private)]   |
|  +-------+       +-----------+       +--------------------+   |
|  | nginx | <---> |  api app  | <---> | mysql / mongodb db |   |
|  +-------+       +-----------+       +--------------------+   |
|                  (in BOTH nets)      (blocked from nginx!)    |
+---------------------------------------------------------------+
```

| Env Variable Method | Example in `docker-compose.yml` | Best Use Case |
|---|---|---|
| **Inline `environment`** | `DB_HOST: db` | Safe non-secret defaults |
| **`.env` Placeholder** | `MYSQL_USER: ${MYSQL_USER}` | Hiding passwords out of Git |
| **External `env_file`** | `env_file: [./config.env]` | Loading separate `dev` / `prod` settings files |

---

### 4. Practical YAML Examples

#### Example A: Inline + `.env` + `env_file` Together
```text
# File: .env (ignored by Git!)
MYSQL_USER=appadmin
MYSQL_PASSWORD=supersecret
```
```yaml
services:
  web:
    image: my-web-app:1.0
    env_file:
      - ./config.env
    environment:
      DB_HOST: db
      DB_USER: ${MYSQL_USER}
      DB_PASSWORD: ${MYSQL_PASSWORD}
    depends_on:
      - db
```

#### Example B: Separate `frontend` & `backend` Networks
```yaml
services:
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
    networks:
      - frontend

  app:
    image: my-api:1.0
    networks:
      - frontend
      - backend

  db:
    image: mysql:8
    environment:
      MYSQL_ROOT_PASSWORD: ${MYSQL_PASSWORD}
    networks:
      - backend

networks:
  frontend:
  backend:
    internal: true   # Keeps database safe from outside internet
```

---

### 5. Advantages & Security Tips
- **Advantages:** No hardcoded IPs or secrets, quick environment switching, and stronger database security by separating public and internal networks.
- **Safety Rule:** Always list `.env` inside `.gitignore` so private passwords never get uploaded to GitHub.

---

### 6. Exam Memory Hook
- **3 Env Var Options:** **Inline `environment`**, **`.env` `${VAR}` substitution**, and **`env_file`**.
- **Default Network:** Private bridge + **automatic DNS via service name**.
- **2-Tier Security:** Split into `frontend` and `backend` (`internal: true`) networks so `nginx` cannot reach `db` directly.""",
        "examTip": "Show all **3 env var methods** (inline, `.env` `${VAR}`, `env_file`) plus a clean **`frontend` / `backend` custom network YAML**.",
    },
    {
        "id": "cont-12",
        "unitNumber": 4,
        "topics": ["ConfigMaps & Minikube"],
        "coreRelevance": 10,
        "primaryQuestion": "Explain Minikube and ConfigMap with suitable examples.",
        "sources": [("Winter 2025", "Q.4 (b)")],
        "solution": r"""### 1. Introduction / Definition
**Minikube** is a free tool that creates a small **single-computer Kubernetes cluster** right on your laptop (using Docker or VirtualBox) so you can practice and test Kubernetes apps locally without paying for cloud servers. A **ConfigMap** is a Kubernetes storage object that keeps **non-secret settings** (like database hosts or app modes) as simple key–value pairs outside your container image.

---

### 2. Detailed Explanation

#### A. Minikube (Kubernetes on Your Laptop)
1. **All-in-One Single Node:** Packs both the Kubernetes Brain (Master Control Plane) and Worker tools into one local machine so you get real Kubernetes behavior locally.
2. **Easy Drivers:** Runs cleanly via `--driver=docker`, VirtualBox, VMware, or Hyper-V on Windows, Mac, and Linux.
3. **Helpful Add-Ons:** Includes one-command add-ons like `minikube dashboard` (visual browser screen), `ingress`, and `metrics-server`.
4. **Quick Browser Testing:** Running `minikube service <name>` automatically creates a local link so you can open your Pod app in Chrome/Edge instantly.

#### B. ConfigMap (Keeping Settings Outside Container Images)
5. **No Rebuilding for Small Changes:** Instead of baking `DB_HOST` or `APP_MODE=dev` directly into your `Dockerfile`, ConfigMaps store them in Kubernetes and plug them in when the Pod starts—so the same container image works in dev, testing, and production.
6. **3 Ways Pods Read ConfigMaps:**
   - As individual **Environment Variables**.
   - All keys loaded at once via **`envFrom`**.
   - As **mounted files** (like `nginx.conf` or `app.properties`) inside a Pod folder.
7. **ConfigMap vs. Secret:** Use **ConfigMap** only for normal plain-text settings; save passwords, tokens, and keys inside **Kubernetes Secrets**!

---

### 3. Visual Flow & Minikube Commands Table

```text
[ConfigMap: app-config]  (DB_HOST=mysql, DB_PORT=3306)
        |
        +---> (envFrom / configMapRef) ---> [Pod Environment Variables]
        |
        +---> (volumeMount) --------------> [/etc/config/app.properties]
```

| Minikube Command | What It Does |
|---|---|
| `minikube start --driver=docker` | Turns on your local Kubernetes cluster |
| `minikube status` | Checks if Kubernetes Master & Worker parts are healthy |
| `minikube dashboard` | Opens the built-in Kubernetes web UI |
| `minikube service my-app-svc` | Opens your app URL in the browser |
| `minikube stop` / `minikube delete` | Pauses or removes your local cluster |

---

### 4. Practical Examples

#### Example 1: Creating & Linking a `ConfigMap` into a Pod
```yaml
# 1. ConfigMap definition (app-config.yaml)
apiVersion: v1
kind: ConfigMap
metadata:
  name: app-config
data:
  DB_HOST: mysql
  DB_PORT: "3306"
  APP_MODE: staging
---
# 2. Pod loading all keys via envFrom
apiVersion: v1
kind: Pod
metadata:
  name: backend-pod
spec:
  containers:
    - name: api
      image: my-api:1.0
      envFrom:
        - configMapRef:
            name: app-config
```

#### Example 2: Running & Checking Inside Minikube
```bash
minikube start --driver=docker
kubectl apply -f app-config.yaml
kubectl exec backend-pod -- env | grep DB_
# Prints: DB_HOST=mysql, DB_PORT=3306
```

---

### 5. Advantages & Limitations
- **Minikube:** Zero cloud bills and fast offline practice; *limit:* since it is only 1 node, you cannot test multi-server cloud crashes or real internet load balancers.
- **ConfigMap:** Separates settings from code so images stay reusable; *limit:* stores text unencrypted, so never put passwords inside a ConfigMap.

---

### 6. Exam Memory Hook
- **Minikube** = Local **1-node Kubernetes cluster** (`start`, `status`, `dashboard`, `service`).
- **ConfigMap** = Plain-text **key–value settings** passed via `envFrom -> configMapRef` or mounted files.
- **Safety Rule:** Normal settings -> **ConfigMap**; Passwords/API Keys -> **Secret**.""",
        "examTip": "Include practical Minikube commands (`start`, `status`, `dashboard`, `service`) plus a full YAML linking `ConfigMap` to a Pod via `envFrom -> configMapRef`.",
    },
    {
        "id": "cont-13",
        "unitNumber": 5,
        "topics": ["Container Security & Image Scanning", "Monitoring & Management Best Practices"],
        "coreRelevance": 10,
        "primaryQuestion": "Discuss security and monitoring best practices for containerized environments.",
        "sources": [("Winter 2025", "Q.5 (b)")],
        "solution": r"""### 1. Introduction / Definition
Because containers share the host computer's main OS kernel and restart frequently across servers, keeping them safe and reliable requires two things: **layered security rules** (protecting images, passwords, and runtime permissions) and **central monitoring** (collecting live CPU/RAM metrics, logs, and health alerts before outages hit users).

---

### 2. Detailed Explanation

#### A. Container Security Best Practices (6 Rules)
1. **Don't Run as `root` Admin:** Set `USER appuser` inside your `Dockerfile` (and `runAsNonRoot: true` in Kubernetes). Even if a hacker breaks into the app, they cannot take over the whole server as admin.
2. **Use Tiny Official Base Images:** Pick `alpine` or `distroless` official images. Having fewer extra Linux programs and no shell (`bash`) gives attackers far less to abuse.
3. **Scan Images Automatically for Bugs:** Check every new image in your CI pipeline with **Trivy**, **Docker Scout**, or **Snyk** to catch known security holes (CVEs) before going live.
4. **Lock Container Permissions & Disk (`Read-Only`):** Run containers with `--cap-drop=ALL` (remove extra OS powers) and `--read-only` root filesystem so attackers cannot tamper with files.
5. **Never Put Passwords Inside `Dockerfile`:** Keep API keys and DB passwords in **Kubernetes Secrets**, **Docker Secrets**, or **HashiCorp Vault**, never inside `ENV` or `COPY .env`.
6. **Set CPU/RAM Caps & Network Rules:** Set memory/CPU limits (`limits`) so one buggy app cannot freeze the server, and use **NetworkPolicies** so public frontend containers cannot touch database containers directly.

#### B. Container Monitoring Best Practices
7. **Track Live CPU, Memory & Crashes:** Collect live resource graphs with **cAdvisor + Prometheus** and view easy visual dashboards in **Grafana**.
8. **Send Logs to One Central Place:** Print logs straight to screen output (`stdout`/`stderr`) instead of files inside containers, then gather them centrally using **Fluentd / Filebeat -> Elasticsearch + Kibana (ELK/EFK)** or **Grafana Loki** so logs survive even after a crashed container disappears.
9. **Add Health Checks (`HEALTHCHECK` / Probes):** Add Docker `HEALTHCHECK` and Kubernetes **Liveness & Readiness Probes** so stuck containers get restarted automatically and stop receiving traffic until ready.

---

### 3. Visual Flow & Quick Summary Table

```text
SECURITY:   [Tiny Image + Non-Root USER] -> [Trivy Scan] -> [Vault Secrets] -> [CPU Caps + Read-Only]
MONITORING: [App stdout & metrics] ------> [Prometheus + cAdvisor] -----> [Grafana Charts & Alerts]
                                    \----> [Fluentd / Filebeat] --------> [ELK / Kibana Central Logs]
```

| Area | Best Practice | Tool / Flag Used |
|---|---|---|
| **User Safety** | Never run as `root` admin | `USER appuser`, `runAsNonRoot: true` |
| **Tiny Base** | Strip extra OS tools & shells | `alpine` or Google `distroless` |
| **Bug Scanning** | Catch known CVEs on every build | `Trivy`, `Docker Scout`, `Snyk` |
| **Locked Runtime** | Read-only disk + CPU/RAM caps | `--read-only`, `--cap-drop=ALL`, `limits` |
| **Metrics & Logs** | Central charts & saved logs | `Prometheus + Grafana`, `ELK / Loki` |

---

### 4. Practical Example (Safe Kubernetes Container Settings)
```yaml
containers:
  - name: api
    image: myorg/api:1.4.0
    securityContext:
      runAsNonRoot: true             # Block root admin access
      readOnlyRootFilesystem: true   # Block runtime file tampering
      allowPrivilegeEscalation: false
    resources:
      limits:
        cpu: "500m"
        memory: "256Mi"              # Stop runaway memory crashes
    livenessProbe:
      httpGet: { path: /healthz, port: 8080 }
      initialDelaySeconds: 10
```

---

### 5. Operational Benefits
- **Benefits:** Blocks hackers from taking over the host OS, stops vulnerable packages before deployment, fixes frozen containers automatically, and saves logs so bugs are easy to trace after crashes.

---

### 6. Exam Memory Hook
- **6 Security Tips:** *Non-root user, Tiny base image, Trivy scan, Read-only FS + drop caps, External Secrets, CPU/RAM limits + NetworkPolicies*.
- **3 Monitoring Pillars:** *Metrics (**Prometheus + Grafana**), Central `stdout` Logs (**ELK / Loki**), Auto Health Probes (**Liveness/Readiness**)*.
- Never save logs inside container disks—always send to **`stdout`**!""",
        "examTip": "Split clearly into **Security (6 concrete practices)** and **Monitoring (3 concrete practices)** and include a safe Kubernetes/Docker config snippet.",
    },
    {
        "id": "cont-14",
        "unitNumber": 3,
        "topics": ["Compose Networking & Scaling"],
        "coreRelevance": 8,
        "primaryQuestion": "Explain how to scale services using Docker Compose.",
        "sources": [("Winter 2025", "Q.3 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
**Scaling services in Docker Compose** means automatically running **several identical copies (replicas)** of a container—such as running 3 or 5 copies of a web server instead of 1—so your app can handle heavy user traffic or finish background jobs much faster on one Docker machine.

---

### 2. Detailed Explanation
Docker Compose lets you scale services either quickly from the terminal or permanently inside `docker-compose.yml`:

1. **Quick Terminal Scaling (`--scale` Flag):**
   - Adding `--scale <service>=<count>` to `docker compose up -d` starts multiple copies sharing the exact same image, settings, and network.
2. **Scaling Without Restarting Other Services (`--no-recreate`):**
   - If your database is already live, adding `--no-recreate` adds or removes copies of your worker/web container *only*, leaving your database running uninterrupted.
3. **Saving Default Count in YAML (`deploy.replicas`):**
   - Inside `docker-compose.yml`, adding `deploy: replicas: 3` makes Compose launch 3 copies automatically every time the stack starts.
4. **Solving the Port Clash Error (Important Exam Point!):**
   - If a scaled service fixes a host port like `ports: ["8080:80"]`, container #2 will **crash** because two containers cannot share host port `8080` at the same time!
   - **How to Fix It:** Do **not** bind a fixed host port on the scaled service (use internal `expose: ["3000"]` instead), and put one **NGINX or Traefik Load Balancer** in front on port `80`.
5. **Automatic Traffic Splitting:**
   - Docker Compose's built-in DNS spreads calls across all replicas automatically, or your NGINX proxy sends visitors round-robin to `web-1`, `web-2`, `web-3`.
6. **Keep Scaled Containers Stateless:**
   - Never save login sessions or user uploads on a scaled container's local disk—keep sessions in **Redis** and files in a shared Volume so any copy can serve any user.

---

### 3. Traffic Flow Diagram & Scaling Options Table

```text
                         +---> [web-1 (:3000)] --+
[User :80] -> [NGINX Proxy] ---> [web-2 (:3000)] --+--> [Shared Redis / DB]
                         +---> [web-3 (:3000)] --+
               (No fixed host ports on web-1/2/3!)
```

| Method | Exact Command / YAML | Best Used When |
|---|---|---|
| **Quick Startup Scale** | `docker compose up -d --scale web=3` | Quick testing or handling extra work |
| **Live Safe Scale** | `docker compose up -d --scale worker=5 --no-recreate` | Adding workers without restarting DB |
| **Saved in YAML** | `deploy: { replicas: 3 }` | Always starting with 3 copies by default |

---

### 4. Practical Working Example
```yaml
services:
  proxy:
    image: nginx:alpine
    ports:
      - "80:80"         # Only the front proxy binds public port 80
    depends_on:
      - web

  web:
    image: my-node-app:1.0
    expose:
      - "3000"          # Internal port only — safe to duplicate!
    deploy:
      replicas: 3
```
**Commands:**
```bash
docker compose up -d                    # Starts 1 proxy + 3 web copies
docker compose up -d --scale web=5      # Increases web copies from 3 to 5 live
docker compose ps                       # Shows web-1 through web-5 running
```

---

### 5. Advantages & Limitations
- **Advantages:** Scales apps in seconds with one command, handles traffic bursts cleanly, and great for testing load locally.
- **Limitations:** Docker Compose only runs on **one physical computer**. If you need apps to scale across many cloud servers automatically, use **Kubernetes Deployments + Autoscaler (HPA)**.

---

### 6. Exam Memory Hook
- **Terminal Command:** `docker compose up -d --scale web=3` (plus `--no-recreate` for live apps).
- **Port Clash Rule:** Never put fixed host `ports` on a scaled container—use `expose` behind an **NGINX proxy**.
- **Single-Host Limit:** Compose scales on **1 server**; Kubernetes scales across **many servers**.""",
        "examTip": "Show both `--scale` CLI and `deploy.replicas` YAML, and highlight the **port clash error solved by `expose` + NGINX reverse proxy**.",
    },
    {
        "id": "cont-15",
        "unitNumber": 4,
        "topics": ["Helm Package Manager"],
        "coreRelevance": 9,
        "primaryQuestion": "What is Helm? Explain its significance in Kubernetes deployment management.",
        "sources": [("Winter 2025", "Q.4 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
**Helm** is the official **package manager for Kubernetes**—just like `apt` on Linux or `npm` in Node.js. Instead of editing and running 10 separate YAML files by hand every time you deploy to dev or production, Helm packs all your Kubernetes configs into one reusable folder called a **Helm Chart**, making installs, updates, and undos take just one command.

---

### 2. Detailed Explanation
Launching a real app on Kubernetes normally needs many YAML files (`Deployment`, `Service`, `ConfigMap`, `Secret`, `Ingress`). Copying and editing those for dev, QA, and production quickly causes mistakes. Helm fixes this with four easy ideas:

1. **Helm Charts (`Chart.yaml` + `templates/`):**
   - A **Chart** is a neat bundle of Kubernetes YAML files written as flexible templates using placeholders like `{{ .Values.replicas }}`, so you never copy-paste the same file 3 times.
2. **Values Files (`values.yaml`):**
   - Stores changing numbers and names (replica count, image version, DB host) separately from the main templates. Switching from dev to production just swaps `-f prod-values.yaml`!
3. **Releases:**
   - Every time you install a Chart into Kubernetes, Helm creates a numbered **Release** (e.g., `my-shop Rev 1`, `Rev 2`). You can even install two copies side-by-side cleanly.
4. **Public Chart Stores (Artifact Hub / Bitnami):**
   - Lets you install giant ready-made stacks like **Prometheus, Grafana, PostgreSQL, or WordPress** in 10 seconds instead of writing 500 lines of YAML yourself.
5. **1-Command Upgrades & Instant Rollback (Undo):**
   - Helm remembers every installed version in cluster history—if `Rev 2` breaks something, running `helm rollback my-app 1` instantly brings `Rev 1` back.
6. **Automatic Helper Dependencies:**
   - If your app needs `redis` or `mysql`, list them in `Chart.yaml` and Helm downloads and installs them automatically with your app.

---

### 3. Visual Workflow & Helm vs. `kubectl` Table

```text
[Helm Chart (templates/ + Chart.yaml)] + [values.yaml]
                  |
         (Fills in blanks)
                  v
    [Final Kubernetes YAML] ---> [Kubernetes Cluster] ---> [Saved Release v1, v2...]
```

| Task | Plain `kubectl apply` | Using Helm |
|---|---|---|
| **Dev vs. Prod Setup** | Copy-paste and manually edit all YAMLs | Keep 1 Chart, swap `prod-values.yaml` |
| **Version History** | No built-in multi-file history | Tracks every release (`helm history`) |
| **Undo a Bad Update** | Hard across multiple Config/Service files | 1 command: `helm rollback app 1` |
| **Ready Apps (DB, Logs)** | Search and write huge YAML files | Install from Bitnami / Artifact Hub in 1 line |

---

### 4. Practical Example (Chart Folder & CLI Commands)
```text
mychart/
├── Chart.yaml          # App name, version & needed sub-charts
├── values.yaml         # Default values (replicas: 2, tag: "1.0")
└── templates/
    ├── deployment.yaml # Uses {{ .Values.replicas }} placeholder
    └── service.yaml    # Service YAML template
```
```bash
helm repo add bitnami https://charts.bitnami.com/bitnami   # Add software store
helm install my-app ./mychart -f prod-values.yaml          # Install Release (Rev 1)
helm upgrade my-app ./mychart --set image.tag=2.0          # Update cleanly (Rev 2)
helm history my-app                                        # View past revisions
helm rollback my-app 1                                     # Undo back to Rev 1
```

---

### 5. Advantages & Limitations
- **Advantages:** Eliminates duplicate YAML files, keeps dev/prod consistent, installs complex stacks in seconds, and makes updates/rollbacks worry-free.
- **Limitations:** Heavy Go-template code (`{{ ... }}`) inside big charts can feel confusing to debug at first (check with `helm template --dry-run`).

---

### 6. Exam Memory Hook
- **Helm = Package Manager for Kubernetes** (`apt`/`npm` for K8s).
- **3 Golden Words:** **Chart** (template package), **Values** (`values.yaml` settings), **Release** (live installed version).
- **Workflow:** `Chart + values.yaml -> Filled YAML -> K8s Release`.
- **4 Commands:** `helm install`, `helm upgrade`, `helm rollback`, `helm list`.""",
        "examTip": "Include the **`mychart/` folder tree**, the **`Chart + Values -> Release`** flow, and the **`install / upgrade / rollback`** commands.",
    },
    {
        "id": "cont-16",
        "unitNumber": 5,
        "topics": ["Monitoring & Management Best Practices"],
        "coreRelevance": 9,
        "primaryQuestion": "What are the best practices for managing Docker containers and their monitoring?",
        "sources": [("Winter 2025", "Q.5 OR (a)")],
        "solution": r"""### 1. Introduction / Definition
Good **Docker container management and monitoring** keeps your apps fast, small, safe against crashes, and easy to check when problems happen. Following clear everyday rules stops containers from eating all server RAM, filling up the hard drive with old logs, or freezing silently without warning.

---

### 2. Detailed Explanation

#### A. Docker Container Management Rules (5 Rules)
1. **One Main Job Per Container:**
   - Keep each container focused on one job (put Web, Background Worker, and MySQL in 3 separate containers) so each piece can restart or scale on its own.
2. **Keep Images Small (`.dockerignore` + Multi-Stage Builds):**
   - Put `.git`, `node_modules`, and temp files inside `.dockerignore`, and use multi-stage builds so final images carry only what's needed to run—making downloads fast.
3. **Pin Fixed Version Tags (Avoid `:latest` in Production):**
   - Always use exact versions like `node:20.11-alpine` instead of `:latest` so a sudden upstream change never breaks your live site unexpectedly.
4. **Set RAM/CPU Caps & Auto-Restart:**
   - Limit memory and CPU (`--memory="512m" --cpus="1.0"`) so one buggy app cannot freeze the server, and add `--restart=unless-stopped` so crashed containers recover themselves.
5. **Use Named Volumes & Clean Old Junk:**
   - Keep databases in named **Volumes** (`-v db-data:/var/lib/mysql`) and free wasted disk space periodically using `docker system prune`.

#### B. Container Monitoring Rules
6. **Send Logs to Screen (`stdout`/`stderr`) + Rotate Size:**
   - Do not write `.log` files inside container folders; print logs to `stdout` and set `--log-opt max-size=10m` so huge logs never fill up your hard drive.
7. **Add `HEALTHCHECK` inside Dockerfile:**
   - Add a `HEALTHCHECK` test command so Docker automatically flags an app as *unhealthy* if it freezes, even when the process hasn't crashed completely.
8. **Use Central Metrics & Log Dashboards:**
   - Use `docker stats` and `docker logs` on local PCs, and **cAdvisor + Prometheus + Grafana** (for CPU/RAM graphs) + **ELK / Grafana Loki** (for searchable logs) on live servers.

---

### 3. Quick Summary Table

| Area | Best Practice | Simple Reason Why |
|---|---|---|
| **Design** | 1 process per container | Easy restarts & independent scaling |
| **Images** | `.dockerignore` + Multi-stage + Exact tags | Fast downloads & no surprise updates |
| **Stability** | `--memory`, `--cpus`, `--restart` | Stops one container from crashing whole server |
| **Health & Logs** | `HEALTHCHECK` + `stdout` + `max-size` | Spots stuck apps & avoids full disks |
| **Dashboards** | `Prometheus + Grafana` + `ELK / Loki` | Alerts you early before users complain |

---

### 4. Practical Working Example
```dockerfile
# Dockerfile with HEALTHCHECK and exact small base image
FROM python:3.12-alpine
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
HEALTHCHECK --interval=30s --timeout=3s CMD wget -qO- http://localhost:5000/health || exit 1
CMD ["python", "app.py"]
```
```bash
# Run safely with CPU/RAM caps, restart policy, and log limit
docker run -d --name api-svc `
  --memory="512m" --cpus="1.0" `
  --restart=unless-stopped `
  --log-opt max-size=10m --log-opt max-file=3 `
  -p 5000:5000 my-api:1.2.0

docker stats --no-stream api-svc    # Check live CPU & memory usage
docker logs --tail 50 api-svc       # Check last 50 log lines
```

---

### 5. Operational Benefits
- **Benefits:** Prevents server crashes from memory leaks, saves hard disk space with rotated logs and `prune`, detects frozen apps early, and speeds up troubleshooting.

---

### 6. Exam Memory Hook
- **5 Manage Tips:** *1 job/container, Tiny image + `.dockerignore`, Exact tags (no `:latest`), RAM/CPU caps + `--restart`, Volumes + `docker system prune`*.
- **3 Monitor Tips:** *Logs to `stdout` + `max-size`, `HEALTHCHECK` in Dockerfile, `docker stats` + **Prometheus/Grafana & ELK***.""",
        "examTip": "Include a clean `HEALTHCHECK` Dockerfile line plus `docker run` flags (`--memory`, `--cpus`, `--restart`, `--log-opt max-size`) for full practical marks.",
    },
    {
        "id": "cont-17",
        "unitNumber": 5,
        "topics": ["Container Security & Image Scanning"],
        "coreRelevance": 9,
        "primaryQuestion": "How can you secure Docker images and manage vulnerabilities?",
        "sources": [("Winter 2025", "Q.5 OR (b)")],
        "solution": r"""### 1. Introduction / Definition
**Securing Docker images and managing vulnerabilities** means building small, clean images without risky software or leaked passwords, checking image integrity, and automatically scanning images for known security bugs (**CVEs**) before running them. Since every running container copies everything inside its image, safe containers always begin with a safe `Dockerfile`.

---

### 2. Detailed Explanation: 7 Easy Rules for Safe Docker Images

1. **Start from Tiny, Trusted Official Base Images:**
   - Use **Docker Official Images** with slim variants like **`alpine`** or **`distroless`**. Fewer installed Linux tools and no shell mean far fewer security bugs for hackers to target.
2. **Use Multi-Stage Builds:**
   - Compile your app in a big temporary `builder` stage, then copy *only* the final runnable files into a clean tiny final stage—leaving compilers and extra tools out of production.
3. **Never Run as `root` Admin:**
   - By default, Docker containers run as `root` (`UID 0`). Create a normal limited user (`USER appuser`) inside the `Dockerfile` so attackers get zero admin power if the app gets hacked.
4. **Never Put Passwords or Keys in Image Layers:**
   - Every `COPY` or `ENV` line stays permanently readable in `docker history`. Never bake `.env` files, SSH keys, or DB passwords into images—skip junk files via `.dockerignore` and pass secrets only at runtime.
5. **Pin Exact Versions & Checksums:**
   - Use exact version tags (`node:20.11.1-alpine`) or `@sha256:...` digests instead of `:latest` so nobody swaps in tampered code.
6. **Scan Images Automatically (`Trivy` / `Docker Scout`):**
   - Run automated vulnerability scanners (`trivy image`, `docker scout cves`) inside CI pipelines to stop builds automatically whenever `HIGH` or `CRITICAL` bugs show up.
7. **Sign Trusted Images & Rebuild Regularly:**
   - Digitally sign approved images (**Docker Content Trust** / **Cosign**) to prove who built them, and rebuild images regularly to pick up fresh OS security fixes.

---

### 3. Visual Safe Build Flow & Hardened Multi-Stage `Dockerfile`

```text
[Stage 1: Builder (node:20)] -> Download deps & compile code
        | (Copy ONLY final app files)
        v
[Stage 2: Tiny Runtime (alpine + USER appuser)]
        |
        v
[Trivy / Docker Scout Scan] --(0 Critical Bugs)--> [Sign & Push to Private Registry]
```

```dockerfile
# --- Stage 1: Temporary Builder (thrown away at end) ---
FROM node:20-alpine AS builder
WORKDIR /build
COPY package*.json ./
RUN npm ci --only=production
COPY . .

# --- Stage 2: Clean Final Safe Image ---
FROM node:20-alpine
WORKDIR /app
RUN addgroup -S appgrp && adduser -S appuser -G appgrp
COPY --from=builder --chown=appuser:appgrp /build /app
USER appuser
EXPOSE 3000
CMD ["node", "server.js"]
```

---

### 4. Practical Scanning Commands
```bash
# 1. Scan an image and fail build if HIGH or CRITICAL bugs exist
trivy image myapp:1.0 --severity HIGH,CRITICAL --exit-code 1

# 2. Scan using built-in Docker Scout CLI
docker scout cves myapp:1.0

# 3. Check image layers to confirm no secrets were saved accidentally
docker history --no-trunc myapp:1.0
```

---

### 5. Advantages & Real-World Note
- **Advantages:** Cuts image size by 70–90%, prevents admin takeovers, catches known buggy libraries before shipping, and verifies trusted authors.
- **Important Note:** Safe images don't stay safe forever—new security bugs appear every week, so schedule regular **registry scans** and fresh rebuilds!

---

### 6. Exam Memory Hook
- **Build Clean:** *Tiny `alpine`/`distroless` base + Multi-stage builds + `.dockerignore` + Zero hardcoded secrets*.
- **Least Power:** *Always switch to a non-root `USER`*.
- **Check & Trust:** *Auto CVE scan (`Trivy` / `Docker Scout`) + Image signing (`Cosign`) + Regular rebuilds*.""",
        "examTip": "Include a **2-stage hardened `Dockerfile` with `USER appuser`** plus exact scanning commands (`trivy image`, `docker scout cves`).",
    },
]
