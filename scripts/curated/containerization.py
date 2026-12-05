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
        "solution": """### 1. Introduction / Definition
**Containerization** is a lightweight OS-level virtualization technique that packages an application's code together with all its required dependencies (libraries, binaries, runtime, and configuration files) into a single, isolated, portable executable unit called a **container**. It solves the classic *"it works on my machine"* problem by guaranteeing consistent execution across development, testing, and production environments.

### 2. Detailed Explanation
In traditional systems, applications installed directly onto a host operating system often clash over shared library versions. **Traditional Virtualization** solves this via a **Hypervisor** (such as VMware vSphere, Microsoft Hyper-V, Oracle VirtualBox, or KVM) that emulates hardware so each **Virtual Machine (VM)** runs its own complete **Guest OS**. By contrast, **Containerization** shares the underlying **Host OS kernel** while isolating each application inside its own user-space process.

1. **Shared Host Kernel Architecture:** Containers do not boot a full guest OS; they share the host Linux/OS kernel using **namespaces** (for filesystem, process, and network isolation) and **cgroups** (for CPU/memory limits).
2. **Core Components of Containerization:**
   - **Container Image:** Read-only layered template containing the app, libraries, and configuration.
   - **Container Runtime:** Low-level software that executes containers (e.g., `containerd`, `runc`).
   - **Container Engine:** Platform managing images and container lifecycles (e.g., Docker Engine, Podman).
   - **Container Orchestration:** Tools automating multi-host deployment and scaling (e.g., Kubernetes).
3. **How Containerization Works (5 Steps):**
   - Developer writes the application and defines dependencies in a build file (`Dockerfile`).
   - A portable container image is built and tagged.
   - The image is pushed to a central container registry (e.g., Docker Hub).
   - Target hosts pull the image from the registry.
   - The container engine instantiates isolated containers sharing the host OS kernel.
4. **Speed & Lightweight Footprint:** Because containers skip booting an OS kernel, they occupy megabytes instead of gigabytes and start in seconds rather than minutes.
5. **High Server Density & Near-Native Performance:** Without hypervisor translation or duplicate OS overhead, a single physical host can run far more containers at near-native CPU/memory speed.
6. **When Virtualization Still Wins:** VMs remain preferable when strong hardware-level security isolation is mandatory or when running fundamentally different OS kernels (e.g., Windows Server alongside Ubuntu) on the same physical server.

### 3. Visual / Structured Comparison

```text
   VIRTUALIZATION (Hypervisor / VMs)          CONTAINERIZATION (Container Engine)
+-------------------------------------+    +-------------------------------------+
|   App A    |   App B    |   App C   |    |   App A    |   App B    |   App C   |
|  Bins/Libs |  Bins/Libs | Bins/Libs |    |  Bins/Libs |  Bins/Libs | Bins/Libs |
|  Guest OS  |  Guest OS  |  Guest OS |    +-------------------------------------+
+-------------------------------------+    |  Container Engine (Docker/Podman)   |
|   Hypervisor (VMware / KVM / HV)    |    +-------------------------------------+
+-------------------------------------+    |           Host OS Kernel            |
|          Host OS / Hardware         |    +-------------------------------------+
+-------------------------------------+    |              Hardware               |
                                           +-------------------------------------+
```

| Feature | Virtualization (VMs) | Containerization |
|---|---|---|
| **OS Requirement** | Separate full Guest OS for each VM | Shares the Host OS Kernel |
| **Boot / Startup Time** | Minutes (must boot entire OS) | Seconds (starts process directly) |
| **Resource Usage** | High (GBs of RAM and disk per VM) | Very Low (MBs; minimal overhead) |
| **Isolation Level** | Strong (Hardware/Hypervisor-level) | Moderate (Process-level via namespaces) |
| **Portability** | Limited / Moderate (heavy VM images) | High (runs consistently anywhere) |
| **Performance** | Lower than native (hypervisor layer) | Near-Native |
| **Examples** | VMware ESXi, Hyper-V, VirtualBox, KVM | Docker, Kubernetes, Podman, containerd |

### 4. Practical Examples
- **Virtualization Example:** An enterprise IT team uses **VMware vSphere / KVM** on one bare-metal server to run a legacy **Windows Server** billing VM alongside an **Ubuntu Linux** ERP VM, each allocated dedicated vCPUs and 8 GB RAM.
- **Containerization Example:** A cloud-native engineering team packages a **Node.js backend**, **NGINX proxy**, and **MongoDB database** as separate **Docker containers** on one Linux host—booting the entire stack in ~2 seconds with identical behavior on laptops and AWS/GCP clusters.

### 5. Advantages & Limitations
- **Advantages of Containerization:** High portability, rapid startup, low CPU/RAM overhead, consistent dev-to-prod environments, and seamless CI/CD & microservices support.
- **Limitations / Challenges:** Shares one kernel (a kernel vulnerability affects all containers on the host), persistent storage requires explicit volume management, and cross-OS mixing (Linux container natively on bare-metal Windows without a Linux VM) is restricted.

### 6. Exam Memory Hook
- **Containerization = App + Dependencies in an isolated box** sharing the **Host OS Kernel**.
- **Hypervisor (VMs)** abstracts *hardware* (Guest OS, minutes to boot, heavy); **Container Engine** abstracts the *OS* (shared kernel, seconds to boot, lightweight).
- Remember the **4 components**: *Image, Runtime (`containerd`), Engine (`Docker`), Orchestrator (`Kubernetes`)*.
- Highlight **Portability, Speed, Density, and Near-Native Performance** in the comparison table.""",
        "examTip": "Always draw the side-by-side layered stack diagram (Guest OS vs Shared Host Kernel) and include at least 6 comparison dimensions with real tool names.",
    },
    {
        "id": "cont-02",
        "unitNumber": 2,
        "topics": ["Docker Architecture"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain the architecture and key components of Docker.",
        "sources": [("Winter 2025", "Q.2 (a)")],
        "solution": """### 1. Introduction / Definition
**Docker** follows a **client–server architecture** designed to build, ship, and run applications inside lightweight containers. In this model, the **Docker Client** communicates with a persistent background service—the **Docker Daemon (`dockerd`)**—using a REST API over UNIX sockets or a network interface to manage images, containers, networks, and volumes.

### 2. Detailed Explanation
Docker separates user command entry from container execution and image distribution across six cooperating components:

1. **Docker Client (`docker` CLI):**
   - Primary interface through which developers interact with Docker using commands such as `docker build`, `docker pull`, and `docker run` (or graphical UIs).
   - The client does not execute containers itself; it translates CLI commands into REST API calls sent to a local or remote Docker Daemon.
2. **Docker Daemon (`dockerd` / Docker Engine):**
   - The core background service acting as the "brain" of Docker on the host machine.
   - Listens to REST API requests and performs the heavy lifting: building images from Dockerfiles, pulling/pushing images, managing container lifecycles, and creating virtual networks and volumes.
   - Internally delegates container supervision and OCI execution to `containerd` and `runc`.
3. **Docker Host:**
   - The physical server or virtual machine running the Docker Daemon, storing cached local images, and executing active containers.
4. **Docker Images:**
   - Read-only, layered filesystem templates containing application source code, runtime, libraries, and environment configurations.
   - Constructed step-by-step from a `Dockerfile` (e.g., `Ubuntu`, `NGINX`, `OpenStack`, `Python`) and stored locally or in a registry.
5. **Docker Containers:**
   - Live, runnable instances of Docker images isolated by Linux namespaces and cgroups. Each container adds a thin writable layer on top of the read-only image layers.
6. **Docker Registry:**
   - Centralized storage and distribution system for Docker images (e.g., **Docker Hub** for public images, or private registries like AWS ECR/Harbor). Supports `docker push` (upload) and `docker pull` (download).

### 3. Visual / Architecture Diagram & Component Table

```text
+--------------------+      REST API       +----------------------------------------+
|   Docker Client    | ==================> |              Docker Host               |
|   (docker CLI)     |                     |  +----------------------------------+  |
|                    |                     |  |      Docker Daemon (dockerd)     |  |
| - docker build     |                     |  |   (containerd / runc runtime)    |  |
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

| Component | Role in Docker Architecture | Example / Command |
|---|---|---|
| **Docker Client** | User interface issuing REST commands | `docker run -d nginx` |
| **Docker Daemon** | Background engine managing all Docker objects | `dockerd` |
| **Docker Host** | Machine hosting the daemon, images, and containers | Linux VM / Local PC |
| **Docker Image** | Read-only layered software template | `ubuntu:22.04`, `nginx` |
| **Docker Container** | Isolated executing instance of an image | Running web server |
| **Docker Registry** | Repository storing/distributing images | Docker Hub |

### 4. Step-by-Step Workflow (Build → Pull → Run)
1. **Build (`docker build`):** User issues `docker build -t myapp:1.0 .` from the client. `dockerd` reads the `Dockerfile` top-to-bottom and builds a layered image on the Docker Host (optionally pushed via `docker push`).
2. **Pull (`docker pull`):** User runs `docker pull nginx`. `dockerd` checks local cache; if missing, it contacts the Docker Registry (Docker Hub) and downloads the image layers onto the Docker Host.
3. **Run (`docker run`):** User executes `docker run -d -p 80:80 nginx`. `dockerd` pulls the image (if needed), creates a writable container layer, allocates network/storage, and launches the container process.

### 5. Advantages & Applications
- **Decoupled Remote Management:** One Docker Client can manage remote Docker Daemons on cloud servers securely over TLS/SSH.
- **Registry-Driven Distribution:** Teams share immutable images across dev, QA, and production seamlessly.
- **Applications:** Hosting web servers (NGINX/Apache), databases (MySQL/MongoDB), CI/CD build runners, and microservices.

### 6. Exam Memory Hook
- **Client–Server Model:** `Docker CLI` → REST API → `dockerd` (on Docker Host) ↔ `Docker Registry`.
- **6 Key Components:** *Client, Daemon, Host, Images, Containers, Registry*.
- **3 Core Workflows:** **Build** (`docker build`), **Pull** (`docker pull`), **Run** (`docker run`).
- **Golden Distinction:** Client issues requests; **Daemon (`dockerd`) does all actual execution and management**.""",
        "examTip": "Draw the 3-block **Client → Docker Host (Daemon + Images + Containers) ↔ Registry** diagram and explicitly walk through **Build, Pull, and Run**.",
    },
    {
        "id": "cont-03",
        "unitNumber": 2,
        "topics": ["Docker Images & Containers", "Docker CLI Commands"],
        "coreRelevance": 13,
        "primaryQuestion": "What are Docker images and containers? Write commands to create, run, and manage Docker containers.",
        "sources": [("Winter 2025", "Q.2 (b)")],
        "solution": """### 1. Introduction / Definition
A **Docker Image** is an immutable, read-only, multi-layered software package containing everything needed to run an application—source code, runtime, system libraries, tools, and configuration. A **Docker Container** is a live, isolated, runnable instance created from a Docker image that executes the application while sharing the host OS kernel.

### 2. Detailed Explanation
Understanding the relationship between images and containers is central to working with the Docker CLI:

1. **Layered Architecture of Docker Images:**
   - Docker images are built sequentially from a `Dockerfile` (a Domain-Specific Language script executed top-to-bottom).
   - Each instruction adds a read-only layer: *Base Image (e.g., Ubuntu/Alpine) → Runtime & Dependencies (Python/Node.js) → Application Code → Final Configuration (`CMD`/`ENV`)*.
   - Multiple containers can safely share the same underlying read-only image layers on disk, saving huge storage space.
2. **Thin Read–Write Container Layer:**
   - When Docker instantiates a container from an image, it attaches a thin **writable layer** on top. Runtime file edits or logs live in this container layer without mutating the base image.
3. **OOP Analogy:** A **Docker Image** is like a **Class** (static blueprint), while **Docker Containers** are **Objects/Instances** created from that class—you can launch 1 or 100 containers from one image.
4. **Creating vs. Running Containers:**
   - `docker create` sets up the writable filesystem and configuration in the *Created* state without executing the process.
   - `docker run` combines pulling (if missing), creating, and starting the container in one command.
5. **Interactive vs. Detached Execution:**
   - Detached mode (`-d`) runs long-lived services (web servers, DBs) in the background; interactive TTY mode (`-it`) attaches your terminal shell inside the container.
6. **Port Mapping & Inspection:**
   - Containers are isolated by default; `-p hostPort:containerPort` exposes services externally, while `docker logs` and `docker exec` enable live debugging.

### 3. Images vs. Containers & Essential Docker CLI Table

| Aspect | Docker Image | Docker Container |
|---|---|---|
| **Nature** | Read-only static template / snapshot | Runnable, writable active instance |
| **Creation Source** | Built via `Dockerfile` or pulled from Registry | Instantiated from a Docker Image |
| **Mutability** | Immutable once built | Ephemeral read–write top layer |
| **Lifecycle Commands** | `docker pull`, `docker build`, `docker rmi` | `docker create`, `run`, `start`, `stop`, `rm` |

```bash
# --- 1. Image Management Commands ---
docker pull nginx:latest                 # Download image from Docker Hub
docker build -t myapp:1.0 .              # Build image from local Dockerfile
docker images                            # List all local images
docker rmi nginx:latest                  # Remove an unused image

# --- 2. Creating & Running Containers ---
docker create --name web1 nginx          # Create container (does not start it)
docker start web1                        # Start a created or stopped container
docker run -d -p 8080:80 --name web nginx  # Pull, create & run in background
docker run -it ubuntu:22.04 bash         # Run container with interactive shell

# --- 3. Inspecting, Debugging & Managing Containers ---
docker ps                                # List currently running containers
docker ps -a                             # List all containers (running + stopped)
docker logs -f web                       # Stream stdout/stderr logs from container
docker exec -it web bash                 # Execute shell inside running container
docker pause web / docker unpause web    # Freeze / resume container processes
docker stop web                          # Gracefully stop running container
docker restart web                       # Restart container
docker rm web                            # Delete a stopped container (-f to force)
```

### 4. Step-by-Step Working Example
Deploying and inspecting an NGINX web server locally:
1. **Pull the image:** `docker pull nginx` downloads read-only NGINX layers from Docker Hub.
2. **Launch container:** `docker run -d --name my-web -p 8080:80 nginx` maps port `8080` on your host to port `80` in the container.
3. **Verify & Inspect:** `docker ps` confirms `my-web` is `Up`, and opening `http://localhost:8080` serves the NGINX welcome page; `docker logs my-web` displays incoming HTTP access logs.
4. **Cleanup:** `docker stop my-web` stops the container, and `docker rm my-web` deletes its writable layer cleanly.

### 5. Advantages & Best Practices
- **Storage Efficiency:** Reusing shared read-only base layers avoids duplicating OS files across containers.
- **Immutability & Rollbacks:** Version-tagged images (`myapp:1.0`, `myapp:1.1`) allow instant rollback if a deployment fails.
- **Best Practice:** Always clean dangling/stopped resources (`docker system prune`) and use **Volumes** when data must outlive `docker rm`.

### 6. Exam Memory Hook
- **Image = Blueprint (read-only layers)**; **Container = Running Instance (+ thin writable layer)**.
- **Image commands:** `pull`, `build -t`, `images`, `rmi`.
- **Container commands:** `create`, `run -d -p`, `ps -a`, `exec -it`, `logs`, `stop`, `rm`.
- Remember **`docker run = docker pull + docker create + docker start`**.""",
        "examTip": "Define Image vs Container clearly, explain **stacked read-only layers + top writable layer**, and organize CLI commands into **Create/Run, Inspect/Debug, Stop/Remove**.",
    },
    {
        "id": "cont-04",
        "unitNumber": 4,
        "topics": ["Kubernetes Architecture"],
        "coreRelevance": 13,
        "primaryQuestion": "Explain the concept of Kubernetes and describe its architecture.",
        "sources": [("Winter 2025", "Q.4 (a)")],
        "solution": """### 1. Introduction / Definition
**Kubernetes (K8s)** is an open-source container orchestration platform (originally developed by Google) that automates the **deployment, scheduling, scaling, networking, load balancing, and self-healing** of containerized applications across clusters of machines. It ensures complex production workloads remain highly available, resilient, and consistent without error-prone manual intervention.

### 2. Detailed Explanation
Managing dozens or thousands of containers manually leads to human error, downtime on container crashes, and IP management chaos. Kubernetes solves this using a declarative **Master–Worker (Control Plane – Data Plane)** cluster architecture:

#### A. Master Node (Control Plane Components)
1. **kube-apiserver (API Server):**
   - The central front-end gateway of Kubernetes. All CLI commands (`kubectl`), dashboard actions, and internal node communications flow through its REST API, which validates requests and updates cluster state.
2. **etcd:**
   - A distributed, consistent key–value database that acts as the cluster's single source of truth, storing all configuration data, secrets, and live state of nodes and pods.
3. **kube-scheduler:**
   - Continuously watches for newly created Pods without an assigned node and selects the best Worker Node based on CPU/RAM availability, affinity rules, taints, and tolerations.
4. **kube-controller-manager:**
   - Runs background reconciliation loops (Node Controller, ReplicaSet Controller, Deployment Controller) that continuously compare *actual state* against *desired state* and trigger corrective actions when pods fail.

#### B. Worker Node Components (Data Plane)
5. **kubelet:**
   - Primary agent running on every Worker Node. It receives Pod specifications (`PodSpecs`) from the API Server and ensures those containers are running and healthy.
6. **Container Runtime:**
   - Low-level software on the worker node responsible for pulling images and running containers inside Pods (e.g., `containerd`, `CRI-O`, or Docker).
7. **kube-proxy:**
   - Network proxy running on each worker node that maintains iptables/IPVS network rules, enabling Pod-to-Pod communication and load balancing for Kubernetes Services.

### 3. Visual Architecture Diagram & Component Table

```text
+-------------------------------------------------------------------+
|                   MASTER NODE (Control Plane)                     |
|  +-----------------+   +---------+   +-----------+   +---------+  |
|  |  kube-apiserver |<->|  etcd   |   |   kube-   |   |  kube-  |  |
|  | (kubectl / REST)|   | (KV DB) |   | scheduler |   |controllr|  |
|  +--------+--------+   +---------+   +-----------+   | manager |  |
+-----------|------------------------------------------+---------+--+
            |  Communicates via API Server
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

| Node Layer | Component | Primary Responsibility |
|---|---|---|
| **Control Plane** | **API Server** | Front-end gateway validating and serving `kubectl` / REST requests |
| **Control Plane** | **etcd** | Distributed key–value store persisting cluster state & config |
| **Control Plane** | **Scheduler** | Assigns unscheduled Pods to suitable Worker Nodes |
| **Control Plane** | **Controller Manager** | Maintains desired state (replaces failed pods, tracks nodes) |
| **Worker Node** | **Kubelet** | Node agent ensuring Pod containers stay running and healthy |
| **Worker Node** | **Container Runtime** | Executes containers (`containerd`, `CRI-O`, Docker) |
| **Worker Node** | **Kube Proxy** | Manages cluster networking rules and Service traffic forwarding |

### 4. End-to-End Orchestration Workflow (Example)
Suppose you deploy an e-commerce stack (`React UI`, `Node.js API`, `MySQL`, `Redis`) using `kubectl apply -f deploy.yaml`:
1. `kubectl` submits the YAML to the **API Server**, which validates and writes the desired state (`replicas: 3`) into **etcd**.
2. **Controller Manager** creates 3 Pod objects; **Scheduler** assigns them across Worker Node 1 and Worker Node 2.
3. Each node's **Kubelet** instructs **containerd** to pull images and start the containers, while **Kube Proxy** wires up Service routing.
4. If Worker Node 2 crashes, Controller Manager immediately notices `actual < desired` and reschedules those Pods onto healthy nodes automatically.

### 5. Advantages of Kubernetes
- **High Availability & Fault Tolerance:** Automatically detects and restarts or reschedules crashed containers.
- **Auto-Scaling & Cost Efficiency:** Dynamically scales pods based on CPU/memory demand without over-provisioning servers.
- **Zero-Downtime Rolling Updates & Rollbacks:** Gradually replaces old versions while keeping traffic flowing.
- **Portable Declarative Infrastructure:** Same YAML manifests run on Minikube, AWS EKS, GCP GKE, and Azure AKS.

### 6. Exam Memory Hook
- **Master Node (4 components):** *API Server, etcd, Scheduler, Controller Manager*.
- **Worker Node (3 components + Pods):** *Kubelet, Kube-Proxy, Container Runtime*.
- **API Server is the only component talking directly to `etcd`**; every other component communicates via the API Server.
- Remember the **7 orchestration functions**: *Scheduling, Scaling, Self-healing, Load Balancing, Service Discovery, Config Management, Rolling Updates*.""",
        "examTip": "Draw the **Master Node (4 components) ↔ Worker Nodes (3 components + Pods)** architecture block diagram and explain each component's exact role.",
    },
    {
        "id": "cont-05",
        "unitNumber": 4,
        "topics": ["Pods, Services & Deployments"],
        "coreRelevance": 12,
        "primaryQuestion": "What is Kubernetes? Explain Pod, Service, and Deployment in brief.",
        "sources": [("Winter 2025", "Q.4 OR (a)")],
        "solution": """### 1. Introduction / Definition
**Kubernetes (K8s)** is an industry-standard open-source container orchestration platform (developed by Google) used to automate the deployment, scaling, networking, and lifecycle management of containerized applications across clusters. Instead of managing individual containers directly, Kubernetes manages workloads using higher-level declarative abstractions—most fundamentally **Pods**, **Services**, and **Deployments**.

### 2. Detailed Explanation of Core Objects

#### 1. Pod (Smallest Deployable Unit)
- A **Pod** is the smallest and simplest execution unit in Kubernetes, encapsulating **one or more tightly coupled containers** (e.g., an app container + a log-shipper sidecar).
- **Shared Network & Storage:** All containers inside the same Pod share a single **unique Pod IP address** and **storage volumes**, allowing them to communicate over `localhost`.
- **Ephemeral Nature:** Pods are temporary/mortal—if a Pod crashes or a node restarts, Kubernetes destroys it and spins up a replacement Pod with a brand-new IP address.

#### 2. Service (Stable Networking & Load Balancing)
- Because Pods die and receive changing IP addresses, clients cannot hardcode Pod IPs. A **Service** defines a **stable virtual IP (`ClusterIP`), DNS name, and access policy** targeting a logical set of Pods via **label selectors** (e.g., `app: my-app`).
- **Four Service Types:**
  - `ClusterIP` (default): Exposes the Service only internally inside the cluster.
  - `NodePort`: Exposes the Service on a static port (`30000–32767`) of every cluster node.
  - `LoadBalancer`: Provisions an external cloud load balancer to route internet traffic to the Service.
  - `ExternalName`: Maps a Service name to an external DNS record.

#### 3. Deployment (Declarative Lifecycle, Scaling & Updates)
- A **Deployment** is a higher-level controller that manages **ReplicaSets** and **Pods** declaratively—you specify the *desired state* (image version, replica count) in YAML, and Kubernetes maintains it continuously.
- **Core Capabilities:**
  - **Scaling:** Easily scale replicas up or down (`replicas: 3` → `10`).
  - **Self-Healing:** Automatically recreates crashed or deleted Pods via its underlying ReplicaSet.
  - **Rolling Updates & Rollbacks:** Updates containers gradually with zero downtime and allows instant rollback (`kubectl rollout undo`) if an update breaks.

### 3. Visual Hierarchy & Combined YAML Example

```text
+-------------------------------+         +-------------------------------+
|    Deployment (app: my-app)   |         |     Service (app-service)     |
|        replicas: 3            |         |   Stable ClusterIP / Port 80  |
+---------------+---------------+         +---------------+---------------+
                | manages ReplicaSet                      | load-balances via labels
        +-------+-------+                                 |
        v       v       v                                 v
     [Pod 1] [Pod 2] [Pod 3]  <---------------------------+
     (shared net/storage inside each Pod)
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

### 4. Step-by-Step Working Example
1. Run `kubectl apply -f app.yaml`. The **Deployment** instructs Kubernetes to start **3 NGINX Pods** labeled `app: my-app`, each receiving its own ephemeral Pod IP.
2. The **Service** (`my-app-svc`) selects all healthy Pods matching `app: my-app` and balances incoming traffic evenly across all 3 Pods.
3. If `Pod 2` crashes, the **Deployment's ReplicaSet** detects only 2 running Pods and spawns a fresh 3rd Pod; the Service automatically removes the dead IP and routes traffic to the new Pod without downtime.

### 5. Advantages & Applications
- **Decoupled Architecture:** Frontend microservices talk to backend Services via DNS names (`http://my-app-svc`) without ever tracking ephemeral Pod IPs.
- **Zero-Downtime Releases:** Rolling updates verify new Pods are ready before terminating old Pods.
- **Applications:** Scalable web backends, multi-tier e-commerce microservices, and stateless REST APIs.

### 6. Exam Memory Hook
- **Pod** = *Smallest unit* (1+ containers sharing `localhost` + storage; ephemeral IP).
- **Service** = *Stable network endpoint* (`ClusterIP`, `NodePort`, `LoadBalancer`, `ExternalName`) routing via labels.
- **Deployment** = *Declarative manager* handling **ReplicaSets, Scaling, Self-Healing, Rolling Updates, and Rollbacks**.
- Hierarchy: **Deployment → ReplicaSet → Pods ← Service (traffic)**.""",
        "examTip": "Show how the three stack together (**Deployment manages Pods; Service routes stable traffic to Pods via `matchLabels`/`selector`**) and list all 4 Service types.",
    },
    {
        "id": "cont-06",
        "unitNumber": 3,
        "topics": ["docker-compose.yml Structure", "Linking Services"],
        "coreRelevance": 12,
        "primaryQuestion": "Write a Docker Compose file for deploying a web application with a database.",
        "sources": [("Winter 2025", "Q.3 OR (b)")],
        "solution": """### 1. Introduction / Definition
**Docker Compose** enables deploying a complete multi-container stack—such as a **Web Application** paired with a **Database**—using a single declarative YAML file (`docker-compose.yml`). With one command (`docker compose up -d`), Compose provisions containers, isolated bridge networking, environment configuration, startup ordering, and persistent storage volumes together.

### 2. Detailed Explanation of Stack Design
Deploying a production-ready Web + Database stack in `docker-compose.yml` requires configuring six essential sections:

1. **`services` Block (`web` & `db`):** Declares both containerized services side-by-side in one stack so they are managed as a single unit.
2. **Image / Build Context:** Specifies a custom `build: .` (or pre-built runtime image like `node:18` / `python:3.12`) for the web tier and an official database image (`mongo` or `mysql:8` / `postgres:16`) for the data tier.
3. **Port Mapping (`ports`):** Exposes the web frontend (`"3000:3000"` or `"8080:80"`) to the host machine while keeping the database port internal (or mapped only for local debugging).
4. **Environment Variables (`environment`):** Passes database credentials (`MONGO_INITDB_ROOT_USERNAME`, `MYSQL_ROOT_PASSWORD`) and connection hostnames (`DB_HOST=mongo` or `DATABASE_URL`) cleanly into containers.
5. **Startup Ordering (`depends_on`) & Automatic Service Linking:** Ensures the database container starts before the web app, and lets the web app connect using the **service name** (`mongo` / `db`) as the hostname over Compose's automatic DNS.
6. **Persistent Named Volumes (`volumes`) & Isolated Networks (`networks`):** Attaches a named volume (`mongo-data:/data/db`) so database records survive container restarts or `docker compose down`, while confining traffic inside a dedicated bridge network (`app-net`).

### 3. Complete `docker-compose.yml` (Web App + MongoDB Database)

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

### 4. Step-by-Step Deployment & Verification Working
```text
[Write docker-compose.yml] -> [docker compose up -d] -> [Pulls node & mongo]
         -> [Creates app-net bridge + mongo-data volume] -> [Starts mongo -> Starts web]
```
1. **Launch stack:** Run `docker compose up -d` in the project directory. Compose automatically creates the `app-net` bridge network and `mongo-data` volume, starts `mongo` first (due to `depends_on`), and then launches `web`.
2. **Service-to-Service Communication:** Inside `web`, the Node.js application resolves hostname `mongo` directly to the MongoDB container's private IP on `app-net`.
3. **Verify & Inspect:**
   ```bash
   docker compose ps              # Check both containers are Up
   docker compose logs -f web     # Verify database connection logs
   docker compose down            # Stop & remove containers (mongo-data volume persists!)
   ```

### 5. Advantages & Best Practices
- **Data Persistence:** Using top-level `volumes` (`mongo-data`) protects database state across upgrades or container recreation.
- **Zero Hardcoded IPs:** Built-in DNS linking via service name (`mongo`) eliminates manual IP configuration.
- **Best Practice:** Move passwords like `secret123` into a `.env` file (referenced via `${MONGO_PASSWORD}`) so secrets aren't committed to Git, and use `healthcheck` + `condition: service_healthy` in production when the app needs the DB to finish initializing before connecting.

### 6. Exam Memory Hook
- **Must-have 5 YAML keys** in Web+DB Compose questions: `services`, `ports`, `environment`, `depends_on`, `volumes` (+ `networks`).
- Web connects to DB using the **service name** as the hostname (e.g., `mongo` or `db`).
- Always declare **named volume** (`mongo-data:/data/db` or `mysql-data:/var/lib/mysql`) at the bottom under top-level `volumes:`.
- `docker compose down` removes containers & networks, **preserving named volumes** unless `-v` is added.""",
        "examTip": "Write a complete syntactically valid `docker-compose.yml` containing **both services, `ports`, `environment`, `depends_on`, named `volumes`, and `networks`**, plus the `up -d` / `ps` / `down` commands.",
    },
    {
        "id": "cont-07",
        "unitNumber": 5,
        "topics": ["Containers in CI/CD Pipelines"],
        "coreRelevance": 12,
        "primaryQuestion": "What is CI/CD? Explain how containers help in CI/CD.",
        "sources": [("Winter 2025", "Q.5 (a)")],
        "solution": """### 1. Introduction / Definition
**CI/CD** stands for **Continuous Integration (CI)** and **Continuous Delivery / Continuous Deployment (CD)**—a set of automated DevOps practices that continuously build, test, package, and release software changes safely to users. **Containers** act as the standardized, immutable execution and packaging backbone across every stage of a CI/CD pipeline, eliminating environment mismatches from developer laptops to production clusters.

### 2. Detailed Explanation
Without containers, CI/CD pipelines suffer from mismatched compiler versions, missing OS libraries, polluted build servers, and fragile deployment scripts. Containers transform CI/CD across six key dimensions:

1. **Environment Parity ("Build Once, Run Anywhere"):**
   - The exact same Docker image built in CI runs unit tests, integration tests, staging verification, and production traffic—eliminating *"it works on my laptop, fails in QA"* bugs.
2. **Ephemeral, Clean CI Build Runners:**
   - CI systems (GitHub Actions, Jenkins, GitLab CI) launch fresh containerized build agents (`python:3.12`, `node:20`, `maven:3.9`) per pipeline run in seconds and destroy them afterward, guaranteeing zero leftover state or cross-job contamination.
3. **Immutable, Versioned Release Artifacts:**
   - Instead of copying loose `.jar`/`.zip` files and manually patching target servers, CI outputs a single tagged, checksummed OCI image (`registry/api:v2.4.1`) containing all code and OS/runtime dependencies.
4. **Spinning Up Realistic Integration Test Dependencies:**
   - Using Docker Compose or Testcontainers inside CI, pipelines spin up disposable PostgreSQL, Redis, or Kafka containers alongside the app to run true end-to-end tests automatically on every Pull Request.
5. **Fast Builds via Image Layer Caching & Parallelism:**
   - Docker caches unchanged dependency layers (`COPY package*.json` → `RUN npm ci`), dramatically reducing CI build times, while stateless container runners execute test suites in parallel.
6. **Zero-Downtime Rollouts & Instant Rollbacks:**
   - Orchestrators like Kubernetes pull the verified image tag from the registry to perform rolling/canary updates; if production error rates spike, rolling back simply redeploys the previous tagged image (`v2.4.0`).

### 3. Visual Pipeline Architecture & Role Summary

```text
[Developer Git Push]
        |
        v
[CI Stage 1: Ephemeral Build Container] --> Compile + Unit Tests
        |
        v
[CI Stage 2: Docker Compose / Testcontainers] --> Integration Tests (App + DB)
        |
        v
[CI Stage 3: docker build + Trivy CVE Scan] --> Push Immutable Image to Registry
        |
        v
[CD Stage 4: Staging -> Production (Kubernetes)] --> Rolling Update / Instant Rollback
```

| CI/CD Stage | Traditional Problem | How Containers Solve It |
|---|---|---|
| **Build** | Missing SDKs / dirty build agents | Ephemeral, pre-packaged build containers |
| **Test** | Hard to test against real DB/cache | Disposable Docker Compose / Testcontainers |
| **Package** | Fragile zip/WAR + manual server setup | Immutable, versioned Docker image |
| **Scan** | Undetected OS library vulnerabilities | Automated `trivy` / `docker scout` image scans |
| **Deploy & Rollback** | Slow scripts, risky manual rollbacks | Declarative K8s rollouts & tag-based rollbacks |

### 4. Step-by-Step Working Example (GitHub Actions + Docker CI/CD)
1. A developer pushes code to `main`.
2. GitHub Actions spins up a runner, executes tests inside a containerized Node.js environment, and builds an image: `docker build -t ghcr.io/org/app:${GITHUB_SHA} .`.
3. A security scanner (`trivy image`) verifies zero critical CVEs, and CI pushes the image to GitHub Container Registry.
4. The CD step runs `kubectl set image deployment/web web=ghcr.io/org/app:${GITHUB_SHA}` to trigger a zero-downtime rolling update on Kubernetes.

### 5. Advantages & Challenges
- **Advantages:** Faster release velocity, reproducible builds, automated integration testing, simplified multi-cloud deployment, and rapid incident recovery.
- **Challenges:** Requires careful CI layer caching configuration, secure registry credential management, and image vulnerability gating to prevent shipping vulnerable base OS packages.

### 6. Exam Memory Hook
- **CI** = Frequent commits + automated build & tests; **CD** = Automated packaging & release to staging/production.
- **4 Pillars of Containers in CI/CD:** *Environment Parity, Ephemeral Build Runners, Immutable Artifacts, Rapid Tag-Based Rollbacks*.
- Draw the **Git Push → Containerized Build/Test → Image Build & Scan → Registry → K8s Deploy** flow.""",
        "examTip": "Always clearly define **both CI and CD**, draw the 5-stage containerized CI/CD flow diagram, and emphasize **immutable artifacts** and **environment parity**.",
    },
    {
        "id": "cont-08",
        "unitNumber": 1,
        "topics": ["Container Lifecycle", "Benefits of Containers", "Real-World Use Cases"],
        "coreRelevance": 11,
        "primaryQuestion": "Describe the container lifecycle. What are the benefits of containerization?",
        "sources": [("Winter 2025", "Q.1 (b)")],
        "solution": """### 1. Introduction / Definition
The **Container Lifecycle** refers to the sequence of distinct operational states a container transitions through from its initial creation out of an image until its permanent removal from the host system: **Created → Running → Paused / Stopped → Deleted**. Understanding these lifecycle transitions allows developers and operators to manage resource consumption, debugging, and cleanups predictably.

### 2. Detailed Explanation: Phases of the Container Lifecycle

1. **Created State (`docker create`):**
   - **Meaning:** The container has been instantiated from a Docker image, allocating its writable filesystem layer, network metadata, and configuration, **but no application process is executing yet**.
   - **Transition:** Moves to *Running* via `docker start` (or skip directly using `docker run`, which executes `create + start` in one step).
2. **Running State (`docker start` / `docker run`):**
   - **Meaning:** The container's main entrypoint process (`PID 1`) is actively executing, accepting requests, and consuming CPU/RAM.
   - **Transitions:** Can transition to *Paused* (`docker pause`) or *Stopped* (`docker stop`, or automatically when the main process exits).
3. **Paused State (`docker pause`):**
   - **Meaning:** All processes inside the container are temporarily **frozen/suspended** using the Linux kernel cgroups freezer. Memory state remains intact, though CPU execution halts.
   - **Use & Transition:** Useful for temporary resource throttling or live inspection; returns directly to *Running* via `docker unpause`.
4. **Stopped / Exited State (`docker stop` / `docker kill`):**
   - **Meaning:** Application processes are completely terminated (`SIGTERM`, followed by `SIGKILL` after timeout), releasing CPU and RAM—however, the container's writable filesystem layer, configuration, and logs **remain intact** on disk.
   - **Transitions:** Can be restarted cleanly without recreating via `docker start`, or permanently deleted via `docker rm`.
5. **Deleted State (`docker rm`):**
   - **Meaning:** The container, its metadata, and its ephemeral writable filesystem layer are **permanently erased** from the system (external named volumes remain safe unless `-v` is passed).
   - **Note:** Final state—once deleted, a new container must be created from the image.

### 3. Visual Lifecycle Diagram & Benefits Table

```text
                       (docker run = create + start)
  [Docker Image] ------------------------------------------+
         |                                                 |
   (docker create)                                         v
         v                                           +-----------+
   +-----------+   (docker start)                    |  Running  | <---(docker unpause)---+
   |  Created  | ----------------------------------> |  (PID 1)  |                        |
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
                         |  Deleted  | (Final State)
                         +-----------+
```

#### 10 Key Benefits of Containerization
| Benefit | Explanation |
|---|---|
| **1. Portability** | Runs identically across laptops, data centers, and multi-cloud platforms |
| **2. Lightweight** | Shares the host OS kernel; avoids heavy guest OS duplication |
| **3. Rapid Deployment** | Boots in seconds, enabling instant autoscaling and restarts |
| **4. Application Isolation** | Prevents dependency/library version conflicts across apps |
| **5. Environment Consistency** | Replicates production behavior cleanly in dev and testing |
| **6. Resource Efficiency** | High server density; uses minimal RAM, CPU, and disk space |
| **7. Simplified CI/CD** | Integrates natively with automated build, test, and deploy pipelines |
| **8. Microservices Friendly** | Ideal for breaking monoliths into independently deployable services |
| **9. Version Control & Rollback** | Tagged images enable instant tracking and rollback to older versions |
| **10. Process Security** | Limits filesystem, capability, and resource access per container |

### 4. Step-by-Step Practical Lifecycle Trace
```bash
docker create --name demo nginx      # 1. State: Created (inspectable in `docker ps -a`)
docker start demo                    # 2. State: Running (serving HTTP on port 80)
docker pause demo                    # 3. State: Paused  (frozen in RAM, stops serving)
docker unpause demo                  #    Back to Running
docker stop demo                     # 4. State: Exited  (CPU/RAM freed; logs kept)
docker rm demo                       # 5. State: Deleted (completely removed)
```

### 5. Real-World Applications & Limitations
- **Applications:** Microservices architecture, automated CI/CD testing, cloud-native platforms (Kubernetes), legacy app modernization, edge computing, and AI/ML model packaging.
- **Lifecycle Caution:** Because `docker rm` wipes the container's writable layer, stateful apps (MySQL/MongoDB) must always attach external **Docker Volumes** so data survives container replacement.

### 6. Exam Memory Hook
- **5 Lifecycle States:** `Create → Start (Run) → Pause/Unpause → Stop → Delete (rm)`.
- **`Paused` vs `Stopped`:** *Paused* keeps processes frozen in memory (`unpause` resumes); *Stopped* terminates processes and frees memory (`start` restarts; data layer persists).
- Remember at least **8 of the 10 Benefits**: *Portability, Lightweight, Rapid Deployment, Isolation, Consistency, Resource Efficiency, CI/CD, Microservices, Versioning, Security*.""",
        "examTip": "Draw the 5-state diagram showing exact transitions (`create`, `start`, `run`, `pause/unpause`, `stop`, `rm`) and list 8–10 structured benefits.",
    },
    {
        "id": "cont-09",
        "unitNumber": 2,
        "topics": ["Docker Volumes", "Docker Networks"],
        "coreRelevance": 11,
        "primaryQuestion": "Explain Docker volumes and networks, and demonstrate their usage with examples.",
        "sources": [("Winter 2025", "Q.2 OR (b)")],
        "solution": """### 1. Introduction / Definition
**Docker Volumes** are Docker-managed persistent storage mechanisms that save container data outside a container's ephemeral writable layer so data survives container stops and removals. **Docker Networks** provide virtual networking topologies allowing containers to communicate securely with each other, the host machine, and external networks.

### 2. Detailed Explanation

#### A. Docker Volumes (Persistent Storage)
Containers are **ephemeral**—any file written inside a container's writable layer is lost when `docker rm` runs. Docker solves this through mount mechanisms:
1. **Named Volumes (Recommended):** Created and managed directly by Docker inside `/var/lib/docker/volumes/`. Portable across hosts, easy to back up, and offer high I/O performance.
2. **Bind Mounts:** Map a specific host file or directory (e.g., `-v ./src:/app`) directly into the container—ideal for live code editing during local development.
3. **tmpfs Mounts:** Stored purely in host RAM (never written to disk)—ideal for temporary sensitive secrets or caches.
4. **Key Advantages of Volumes:** True data persistence across upgrades, easy sharing across multiple containers, safe backup/restore workflows, and better performance than writing to the container's union filesystem.

#### B. Docker Networks (Container Communication)
Docker supports pluggable network drivers tailored to single-host and multi-host topologies:
1. **`bridge` (Default Driver):** Isolates containers on a private virtual bridge inside one Docker host. **User-defined bridge networks** automatically provide **built-in DNS service discovery**, letting containers reach each other by **container name** instead of unstable IP addresses.
2. **`host`:** Removes network isolation; the container binds directly to the host OS network interfaces (`--network host`), maximizing raw throughput.
3. **`overlay`:** Creates a distributed virtual network spanning multiple Docker hosts (used by Docker Swarm and cluster orchestrators).
4. **`none`:** Completely disables all external networking for maximum security isolation.

### 3. Visual Comparison & CLI Reference Tables

| Storage / Network Type | Key Characteristics | Typical Use Case |
|---|---|---|
| **Named Volume (`docker volume`)** | Managed by Docker; persists after `docker rm` | Databases (MongoDB, MySQL, Postgres) |
| **Bind Mount (`./host:/cont`)** | Direct host directory mirror | Local source code hot-reloading |
| **Bridge Network (Custom)** | Single-host isolation + automatic container-name DNS | Linking `mongo-express` → `mongodb` |
| **Host Network** | Shared host IP/ports; zero NAT overhead | High-throughput metrics/proxies |
| **Overlay Network** | Encrypted multi-host container mesh | Multi-node cluster services |
| **None Network** | No network interfaces (`lo` only) | Offline batch/security sandboxes |

```text
+-------------------------------------------------------------------+
|               Custom Bridge Network: mongo-network                |
|                                                                   |
|  +-----------------------+     DNS: "mongodb"    +-------------+  |
|  | mongo-express (:8081) | --------------------> |   mongodb   |  |
|  +-----------------------+                       |   (:27017)  |  |
|                                                  +------+------+  |
+---------------------------------------------------------|---------+
                                                          | Volume Mount
                                                          v
                                                [Volume: mongo-data]
                                                (/data/db persisted)
```

### 4. Practical Working Examples

#### Example 1: Persistent Database with a Named Docker Volume
```bash
docker volume create mongo-data
docker volume ls
docker run -d --name my-mongo -v mongo-data:/data/db mongo
# Even if you stop and remove 'my-mongo', re-attaching 'mongo-data' keeps all records!
```

#### Example 2: Linking MongoDB & Mongo Express via a Custom Docker Network
*(Demonstrated directly from practical class workflow)*
```bash
# 1. Create an isolated user-defined bridge network
docker network create mongo-network

# 2. Run MongoDB container attached to mongo-network + persistent volume
docker run -d `
  --name mongodb `
  --network mongo-network `
  -p 27017:27017 `
  -v mongo-data:/data/db `
  -e MONGO_INITDB_ROOT_USERNAME=admin `
  -e MONGO_INITDB_ROOT_PASSWORD=secret `
  mongo

# 3. Run Mongo Express web UI referencing container name "mongodb" directly
docker run -d `
  --name mongo-express `
  --network mongo-network `
  -p 8081:8081 `
  -e ME_CONFIG_MONGODB_ADMINUSERNAME=admin `
  -e ME_CONFIG_MONGODB_ADMINPASSWORD=secret `
  -e ME_CONFIG_MONGODB_SERVER=mongodb `
  mongo-express

# 4. Verify running containers and access UI at http://localhost:8081
docker ps
```

### 5. Advantages & Best Practices
- **Security Isolation:** Place backend databases only on an internal custom bridge network rather than exposing them unnecessarily.
- **Volume Lifecycle Safety:** Decouples stateful data from stateless application updates, allowing safe container replacement without data loss.

### 6. Exam Memory Hook
- **Volumes solve ephemeral storage:** `docker volume create`, `ls`, `rm`, and `-v vol:/path`.
- **4 Network Drivers:** **Bridge** (single-host default), **Host** (shared stack), **Overlay** (multi-host), **None** (isolated).
- **User-defined bridges provide automatic DNS by container name** (e.g., `ME_CONFIG_MONGODB_SERVER=mongodb`).""",
        "examTip": "Cover both **Volumes (Named vs Bind Mounts)** and **all 4 Network drivers (`bridge`, `host`, `overlay`, `none`)**, plus the concrete **`mongo-network` + `mongodb` + `mongo-express`** CLI example.",
    },
    {
        "id": "cont-10",
        "unitNumber": 3,
        "topics": ["docker-compose.yml Structure"],
        "coreRelevance": 10,
        "primaryQuestion": "Define Docker Compose. What is the use of the docker-compose.yml file?",
        "sources": [("Winter 2025", "Q.3 (a)")],
        "solution": """### 1. Introduction / Definition
**Docker Compose** is an official Docker tool used to define, configure, and run **multi-container Docker applications** as a single cohesive unit. Instead of managing multiple containers, networks, and volumes with lengthy individual `docker run` commands, developers declare the entire application stack inside one YAML file named **`docker-compose.yml`** and launch or tear down everything with one command.

### 2. Detailed Explanation: Purpose & Structure of `docker-compose.yml`
Modern applications rarely run inside a single container—an e-commerce app typically requires a frontend (`React/NGINX`), a backend API (`Node.js/Django`), a relational or NoSQL database (`MySQL/MongoDB`), and a cache (`Redis`). The `docker-compose.yml` file (written in human-readable **YAML**) serves as the single declarative blueprint for this stack:

1. **Declarative Stack Definition (`services`):** Lists every container service in the application along with its image, Dockerfile build path, port mappings, volumes, and startup commands.
2. **Versioned Infrastructure as Code (IaC):** Stored in Git right alongside source code, guaranteeing that every developer, CI runner, and staging server launches the exact same topology.
3. **Automatic Private Networking:** When Compose runs, it automatically creates a dedicated isolated bridge network where services discover and talk to each other simply by their **service names** (e.g., `db`, `redis`).
4. **Dependency & Startup Ordering (`depends_on`):** Controls the order in which dependent services start (such as starting `db` before `web`).
5. **Centralized Configuration & Persistence (`environment`, `volumes`):** Keeps runtime environment variables and top-level persistent volumes cleanly organized in one place.
6. **Single-Command Lifecycle Management:** Replaces complex shell scripts with unified commands (`docker compose up -d`, `stop`, `logs`, `ps`, `down`).

### 3. Key `docker-compose.yml` Sections & CLI Commands

```text
Write docker-compose.yml -> Run `docker compose up` -> Pull/Build Images
   -> Create Containers -> Create Shared Bridge Network -> Link via Service Names -> App Runs as 1 Unit
```

| YAML Section / Option | Purpose in `docker-compose.yml` |
|---|---|
| **`version`** | Optional (legacy v3.8 schema marker; modern Compose V2 omits or accepts it) |
| **`services`** | Declares each container in the stack (e.g., `web`, `db`, `redis`) |
| **`image` / `build`** | Specifies a registry image (`nginx`) or custom `Dockerfile` context (`./web`) |
| **`ports`** | Maps `hostPort:containerPort` (`"80:80"`) |
| **`environment` / `env_file`** | Injects environment variables or loads `.env` config files |
| **`volumes`** | Attaches named persistent volumes or bind mounts (`./data:/var/lib/mysql`) |
| **`depends_on`** | Defines startup dependency order (`web` waits for `db`) |
| **`command`** | Overrides the image's default startup command (`["python", "app.py"]`) |

```bash
docker compose up -d      # Build/pull images, create network/volumes, start all services in background
docker compose ps         # List status of all containers in the Compose stack
docker compose logs -f    # View combined logs across services
docker compose exec web sh  # Open an interactive shell inside the 'web' service
docker compose down       # Stop and remove containers and networks cleanly
```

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
Running `docker compose up -d` starts both `db` and `web` on a shared bridge network, exposes NGINX on host port `80`, and persists MySQL data in `mysql-data`.

### 5. Advantages & Applications
- **Advantages:** Simplifies complex multi-service workflows, ensures dev/test/prod consistency, isolates each project's network/volumes automatically, and enables instant service scaling (`--scale`).
- **Applications:** Local full-stack development (MERN/Django+Postgres), automated CI integration testing, and reproducible open-source project demos.

### 6. Exam Memory Hook
- **Docker Compose = Multi-container orchestration on a single host via `docker-compose.yml`.**
- **Core YAML keys:** `services`, `image/build`, `ports`, `environment`, `volumes`, `depends_on`, `networks`.
- **Lifecycle:** Write YAML → `docker compose up` → Auto-network + DNS linking → Manage with `ps`/`logs`/`exec`/`down`.
- Services automatically communicate using **service names as hostnames**.""",
        "examTip": "Define Docker Compose clearly, show the YAML sections table (`services`, `image/build`, `ports`, `volumes`, `environment`, `depends_on`), and include a clean working YAML + Compose lifecycle flow.",
    },
    {
        "id": "cont-11",
        "unitNumber": 3,
        "topics": ["Environment Variables", "Compose Networking & Scaling"],
        "coreRelevance": 10,
        "primaryQuestion": "Describe the use of environment variables and networking in Docker Compose.",
        "sources": [("Winter 2025", "Q.3 (b)")],
        "solution": """### 1. Introduction / Definition
In **Docker Compose**, **environment variables** externalize configuration values and credentials (ports, database passwords, debug flags) from container images so the exact same `docker-compose.yml` adapts effortlessly across development, testing, and production. **Docker Compose networking** automatically creates isolated virtual networks allowing multi-container services to discover and communicate securely using service names instead of fragile IP addresses.

### 2. Detailed Explanation

#### A. Ways to Manage Environment Variables in Compose
1. **Inline (`environment:` key):** Defined directly inside a service block as key–value pairs or list items (`MYSQL_USER=root`). Best for non-sensitive defaults like `DB_HOST=db` or `PORT=5000`.
2. **Project `.env` File Substitution:** Compose automatically reads a `.env` file in the project root and substitutes `${VARIABLE}` placeholders inside `docker-compose.yml` (keeping secrets out of version control).
3. **External `env_file:` Reference:** Loads an entire environment file (`./config.env` or `./.env.prod`) directly into a container's runtime environment—ideal when separating dev, staging, and prod configs.
4. **Benefits of Environment Variables:** Separates secrets/config from code, increases Compose file portability across environments, and prevents baking sensitive credentials into Docker images.

#### B. Networking Behavior in Docker Compose
5. **Default Shared Bridge Network:** By default, running `docker compose up` creates a dedicated bridge network (`<project>_default`) for the stack. Every container gets a private IP and automatically resolves every other service using its **service name** as a DNS hostname.
6. **Custom Networks (`networks:` top-level key):** Explicitly defining named networks gives finer control over network drivers and isolates different application stacks cleanly.
7. **Multi-Network Segmentation (Frontend vs. Backend Isolation):** A service can join multiple networks (e.g., `api` joins both `frontend` and `backend`), while `db` connects *only* to `backend`—preventing public-facing proxy/web containers from directly reaching the database.

### 3. Visual Network Segmentation & YAML Comparison

```text
+---------------------------------------------------------------+
|                  Docker Compose Stack                         |
|                                                               |
|  [frontend network]             [backend network (isolated)]  |
|  +-------+       +-----------+       +--------------------+   |
|  | nginx | <---> |  api app  | <---> | mysql / mongodb db |   |
|  +-------+       +-----------+       +--------------------+   |
|                  (in BOTH nets)      (unreachable from nginx) |
+---------------------------------------------------------------+
```

| Environment Variable Method | Syntax in `docker-compose.yml` | Best Use Case |
|---|---|---|
| **Inline `environment`** | `DB_HOST: db` | Static non-secret service linking defaults |
| **`.env` Substitution** | `MYSQL_USER: ${MYSQL_USER}` | Keeping passwords/API keys out of Git |
| **External `env_file`** | `env_file: [./config.env]` | Swapping full `dev` / `prod` environment sets |

### 4. Practical YAML Examples

#### Example A: Environment Variables (`.env` + `env_file` + Inline)
```text
# File: .env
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

#### Example B: Multi-Tier Custom Networks (`frontend` & `backend`)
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
    internal: true   # Blocks external internet access to DB tier
```

### 5. Advantages & Security Best Practices
- **Advantages:** Zero hardcoded IPs, clean environment parity (dev/test/prod), and strict network-level defense-in-depth between public and database tiers.
- **Security Tip:** Always add `.env` and `*.env` files to `.gitignore` so credentials are never leaked in source repositories.

### 6. Exam Memory Hook
- **3 Env Var Techniques:** **Inline `environment`**, **`.env` variable substitution (`${VAR}`)**, and **`env_file`**.
- **Default Networking:** Shared bridge network + **automatic DNS via service name**.
- **Custom Multi-Tier Networking:** Split into `frontend` and `backend` networks (`internal: true`) so `nginx` cannot touch `db` directly.""",
        "examTip": "Show all **3 environment variable approaches** (inline, `.env` `${VAR}`, and `env_file`) plus a **2-tier `frontend`/`backend` custom network YAML**.",
    },
    {
        "id": "cont-12",
        "unitNumber": 4,
        "topics": ["ConfigMaps & Minikube"],
        "coreRelevance": 10,
        "primaryQuestion": "Explain Minikube and ConfigMap with suitable examples.",
        "sources": [("Winter 2025", "Q.4 (b)")],
        "solution": """### 1. Introduction / Definition
**Minikube** is an open-source tool that spins up a lightweight **single-node Kubernetes cluster** locally on a developer's laptop (inside Docker, VirtualBox, or Hyper-V) for learning and testing manifests without cloud infrastructure. A **ConfigMap** is a Kubernetes API object that stores **non-confidential configuration data** as key–value pairs so applications remain decoupled from container images.

### 2. Detailed Explanation

#### A. Minikube (Local Kubernetes Simulation)
1. **Single-Node Control + Worker:** Combines Kubernetes Control Plane (`apiserver`, `etcd`, `scheduler`) and Worker components (`kubelet`, `containerd`) inside one local node.
2. **Driver Flexibility:** Runs cleanly using `--driver=docker`, VMware, VirtualBox, or KVM across Linux, macOS, and Windows.
3. **Built-in Developer Add-ons:** Includes instant add-ons like `minikube dashboard` (web UI), `ingress`, and `metrics-server` for testing autoscaling locally.
4. **Local Service Exposure:** Commands like `minikube service <name>` automatically tunnel `NodePort` / `LoadBalancer` URLs to your local browser.

#### B. ConfigMap (Externalized Configuration)
5. **Decoupling Config from Images:** Instead of baking `DB_HOST` or `LOG_LEVEL` into a `Dockerfile`, ConfigMaps store them inside Kubernetes and inject them at runtime—letting the exact same image run across dev, QA, and prod.
6. **Three Consumption Patterns:** Pods can consume ConfigMaps as **(a) individual environment variables**, **(b) bulk `envFrom` variables**, or **(c) mounted configuration files** (like `nginx.conf` or `application.properties`) inside a Pod volume.
7. **ConfigMap vs. Secret:** ConfigMaps store *plain-text non-sensitive settings*; passwords, tokens, and TLS keys belong in Kubernetes **Secrets**.

### 3. Visual Flow & Minikube Command Reference

```text
[ConfigMap: app-config] (DB_HOST=mysql, DB_PORT=3306)
        |
        +---> (envFrom / configMapRef) ---> [Pod Container Env Vars]
        |
        +---> (volumeMount) --------------> [/etc/config/app.properties]
```

| Minikube Command | Purpose |
|---|---|
| `minikube start --driver=docker` | Boots local single-node Kubernetes cluster |
| `minikube status` | Verifies Control Plane & kubelet health |
| `minikube dashboard` | Opens official Kubernetes Web Dashboard |
| `minikube service my-app-svc` | Exposes local Service URL in browser |
| `minikube stop` / `minikube delete` | Halts or completely deletes local cluster |

### 4. Practical Examples

#### Example 1: Creating & Using a `ConfigMap` in a Pod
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
# 2. Pod injecting all ConfigMap keys via envFrom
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

#### Example 2: Running and Verifying on Minikube
```bash
minikube start --driver=docker
kubectl apply -f app-config.yaml
kubectl exec backend-pod -- env | grep DB_
# Output: DB_HOST=mysql, DB_PORT=3306
```

### 5. Advantages & Limitations
- **Minikube Advantages:** Zero cloud cost, fast offline manifest iteration, and built-in dashboard/add-ons; *limitation:* single-node simulation cannot benchmark multi-node cluster failure or high-traffic cloud load balancers.
- **ConfigMap Advantages:** Eliminates image rebuilds for config tweaks and centralizes environment configuration; *limitation:* not encrypted—never store passwords or API secrets inside ConfigMaps.

### 6. Exam Memory Hook
- **Minikube** = Local **single-node K8s cluster** (`start`, `status`, `dashboard`, `service`).
- **ConfigMap** = Externalized **non-sensitive key–value config** injected via `envFrom` (`configMapRef`) or mounted volumes.
- **Golden Rule:** Non-sensitive config → **ConfigMap**; Passwords/Tokens → **Secret**.""",
        "examTip": "Include practical Minikube CLI commands (`start`, `status`, `dashboard`, `service`) plus a full YAML showing `ConfigMap` linked into a Pod via `envFrom -> configMapRef`.",
    },
    {
        "id": "cont-13",
        "unitNumber": 5,
        "topics": ["Container Security & Image Scanning", "Monitoring & Management Best Practices"],
        "coreRelevance": 10,
        "primaryQuestion": "Discuss security and monitoring best practices for containerized environments.",
        "sources": [("Winter 2025", "Q.5 (b)")],
        "solution": """### 1. Introduction / Definition
Because containers share the host OS kernel and run dynamically across clusters, securing and observing containerized environments requires **defense-in-depth security controls** (at image build, registry, and runtime layers) paired with **centralized metrics, logging, and health monitoring** to detect failures or anomalies instantaneously.

### 2. Detailed Explanation

#### A. Security Best Practices
1. **Run Containers as Non-Root Users:** Add `USER nonroot` in `Dockerfile` (and `runAsNonRoot: true` in Kubernetes `securityContext`). If an attacker compromises the app, they cannot gain root privileges on the host.
2. **Use Minimal, Verified Base Images:** Prefer `alpine` or Google `distroless` official images to strip unnecessary shells (`bash`), compilers, and packages, shrinking the attack surface.
3. **Automated Vulnerability Scanning (CI/CD):** Scan every built image with **Trivy**, **Docker Scout**, or **Snyk** to block high/critical CVEs before pushing to registries.
4. **Drop Linux Capabilities & Enforce Read-Only Root FS:** Run containers with `--cap-drop=ALL` and `--read-only` root filesystems (`readOnlyRootFilesystem: true`) so attackers cannot modify binaries at runtime.
5. **Externalize Secrets Safely:** Never bake passwords or API keys into `Dockerfile` `ENV` or `COPY .env` statements; use **Kubernetes Secrets**, **HashiCorp Vault**, or **Docker Secrets**.
6. **Enforce Resource Limits & Network Segmentation:** Configure CPU/memory caps (`--memory`, `--cpus`, K8s `limits`) to prevent resource-exhaustion DoS attacks, and isolate database pods with **NetworkPolicies**.

#### B. Monitoring Best Practices
7. **Collect Real-Time Container Metrics:** Gather CPU throttling, memory/OOM, disk I/O, and network traffic metrics via **cAdvisor + Prometheus** and visualize trends in **Grafana** dashboards.
8. **Centralized `stdout`/`stderr` Logging:** Write application logs strictly to standard output/error streams rather than files inside containers, then aggregate them centrally via **Fluentd / Filebeat → Elasticsearch + Kibana (EFK/ELK)** or **Grafana Loki**.
9. **Health Checks & Orchestrator Probes:** Configure `HEALTHCHECK` in Dockerfiles and **Startup, Readiness, and Liveness Probes** in Kubernetes so hung or deadlocked containers are automatically restarted or removed from load balancers.

### 3. Visual Architecture & Best-Practice Summary

```text
SECURITY LAYERS:  [Minimal Base + Non-Root] -> [Trivy CVE Scan] -> [Vault Secrets] -> [Drop Caps + NetworkPolicy]
MONITORING STACK: [App stdout/metrics] ------> [Prometheus + cAdvisor] -----> [Grafana Dashboards & Alerts]
                                        \\----> [Fluentd / Filebeat] --------> [Elasticsearch + Kibana Logs]
```

| Domain | Practice | Tool / Mechanism |
|---|---|---|
| **Image Security** | Non-root user + minimal base | `USER appuser`, `distroless`/`alpine` |
| **CVE Gating** | Scan images on every build | `Trivy`, `Docker Scout`, `Snyk` |
| **Runtime Hardening** | Drop capabilities + read-only FS + limits | `--cap-drop=ALL`, `--read-only`, `cgroups` |
| **Metrics & Alerts** | Scrape container telemetry & alert | `cAdvisor` + `Prometheus` + `Grafana` |
| **Log Aggregation** | Collect ephemeral container logs | `Fluentd` / `Filebeat` → `ELK` / `Loki` |

### 4. Practical Configuration Example
```yaml
# Hardened Kubernetes Container Spec (Security + Health Monitoring)
containers:
  - name: api
    image: myorg/api:1.4.0
    securityContext:
      runAsNonRoot: true
      readOnlyRootFilesystem: true
      allowPrivilegeEscalation: false
    resources:
      limits:
        cpu: "500m"
        memory: "256Mi"
    livenessProbe:
      httpGet: { path: /healthz, port: 8080 }
      initialDelaySeconds: 10
```

### 5. Benefits & Operational Impact
- **Benefits:** Prevents privilege-escalation host breakouts, blocks compromised packages before production, eliminates silent container hangs, and speeds up root-cause debugging (**lower MTTR**) even after crashed pods vanish.

### 6. Exam Memory Hook
- **6 Security Rules:** *Non-root user, Minimal images, Trivy CVE scan, Drop capabilities + Read-only FS, Secrets Manager/Vault, Resource limits + NetworkPolicies*.
- **4 Monitoring Pillars:** *Metrics (Prometheus + Grafana), Centralized `stdout` logs (EFK/Loki), Liveness/Readiness probes, Automated Alerting*.""",
        "examTip": "Structure clearly into **Security (6 concrete points)** and **Monitoring (3–4 concrete points)** and include a hardened Kubernetes/Docker snippet.",
    },
    {
        "id": "cont-14",
        "unitNumber": 3,
        "topics": ["Compose Networking & Scaling"],
        "coreRelevance": 8,
        "primaryQuestion": "Explain how to scale services using Docker Compose.",
        "sources": [("Winter 2025", "Q.3 OR (a)")],
        "solution": """### 1. Introduction / Definition
**Scaling services in Docker Compose** means dynamically running **multiple identical container replicas** of a stateless service within a Compose stack to handle increased concurrent traffic, improve throughput, or parallelize background job processing on a Docker host.

### 2. Detailed Explanation
Docker Compose provides both CLI-based imperative scaling and YAML-based declarative scaling:

1. **Imperative Scaling via `--scale` Flag:**
   - Passing `--scale <service>=<N>` with `docker compose up -d` spawns `N` replicas of that service sharing the same image, environment, and bridge network.
2. **Zero-Downtime Dynamic Scaling (`--no-recreate`):**
   - When adding or reducing replicas on an already running stack, appending `--no-recreate` scales only the target service while leaving databases and untouched services running uninterrupted.
3. **Declarative Scaling via `deploy.replicas` in `docker-compose.yml`:**
   - Modern Docker Compose (v2+) supports specifying `deploy: replicas: 3` directly inside the service definition so every `docker compose up -d` automatically launches 3 instances.
4. **Avoiding Host Port Collisions (Critical Rule):**
   - If a scaled service maps a fixed host port (`ports: ["8080:80"]`), launching replica #2 **fails** because host port `8080` can bind to only one container at a time.
   - **Solution:** Omit fixed host port bindings (use `expose: ["80"]` or `"80"`) and place a **reverse proxy / load balancer (NGINX or Traefik)** in front of the scaled service.
5. **Load Balancing Across Replicas:**
   - Compose's internal DNS performs **round-robin DNS resolution** across all container replicas sharing the service name, or NGINX/Traefik distributes requests cleanly across them.
6. **Stateless Design Requirement:**
   - Scaled web containers must never store user sessions or uploaded files locally in memory/container FS; store sessions in **Redis** and files in shared volumes/object storage.

### 3. Scaling Methods & Traffic Flow Diagram

```text
                       +---> [web-1 (:80)] --+
[Client :80] -> [NGINX Proxy] ---> [web-2 (:80)] --+--> [Shared Redis / DB]
                       +---> [web-3 (:80)] --+
             (No fixed host ports on web-1/2/3!)
```

| Scaling Method | Command / Syntax | Use Case |
|---|---|---|
| **CLI Scale at Startup** | `docker compose up -d --scale web=3` | Ad-hoc traffic testing / worker pools |
| **Live Dynamic Scale** | `docker compose up -d --scale worker=5 --no-recreate` | Scaling up without restarting DB |
| **YAML Declarative** | `deploy: { replicas: 3 }` | Reproducible default replica count |

### 4. Practical Working Example
```yaml
services:
  proxy:
    image: nginx:alpine
    ports:
      - "80:80"         # Only the proxy binds host port 80
    depends_on:
      - web

  web:
    image: my-node-app:1.0
    expose:
      - "3000"          # Internal container port only; safe to scale!
    deploy:
      replicas: 3
```
**Commands:**
```bash
docker compose up -d                    # Starts 1 proxy + 3 web replicas
docker compose up -d --scale web=5      # Scales web dynamically from 3 to 5 instances
docker compose ps                       # Lists web-1, web-2, ..., web-5
```

### 5. Advantages & Limitations
- **Advantages:** Effortless single-command horizontal scaling for local load testing, worker queues, and parallel microservice testing.
- **Limitations:** Docker Compose only scales containers on a **single Docker host**; for multi-node cluster autoscaling across servers, use **Kubernetes Deployments + Horizontal Pod Autoscaler (HPA)**.

### 6. Exam Memory Hook
- **Command:** `docker compose up -d --scale web=3` (add `--no-recreate` for live stacks) or YAML `deploy.replicas`.
- **Port Collision Trap:** Never bind static host ports (`8080:80`) on a scaled service; use internal `expose` behind an **NGINX/Traefik reverse proxy**.
- **Scope:** Compose scales on **one host**; Kubernetes scales across **multi-node clusters**.""",
        "examTip": "Explain both `--scale` CLI and `deploy.replicas` YAML, and highlight the **host port conflict problem solved by a reverse proxy**.",
    },
    {
        "id": "cont-15",
        "unitNumber": 4,
        "topics": ["Helm Package Manager"],
        "coreRelevance": 9,
        "primaryQuestion": "What is Helm? Explain its significance in Kubernetes deployment management.",
        "sources": [("Winter 2025", "Q.4 OR (b)")],
        "solution": """### 1. Introduction / Definition
**Helm** is the official **package manager for Kubernetes** (comparable to `apt`/`yum` for Linux or `npm` for Node.js). It simplifies defining, installing, upgrading, and rolling back complex multi-resource Kubernetes applications by bundling parameterized YAML templates into reusable packages called **Helm Charts**.

### 2. Detailed Explanation
Deploying a real-world microservice stack in raw Kubernetes requires maintaining dozens of repetitive YAML files (`Deployment`, `Service`, `ConfigMap`, `Secret`, `Ingress`) across dev, staging, and production. Helm solves this through four core concepts and capabilities:

1. **Helm Charts (`Chart.yaml` + `templates/`):**
   - A **Chart** is a structured directory packaging all Kubernetes resource manifests as Go-templated YAML files (`{{ .Values.replicas }}`), eliminating hardcoding and copy-paste drift.
2. **Values Files (`values.yaml`):**
   - Separates environment-specific variables (replica counts, image tags, CPU limits, DB hosts) from template logic. Deploying to dev vs. production requires only swapping `-f prod-values.yaml`.
3. **Releases:**
   - Every installation of a Chart into a Kubernetes cluster creates a tracked, versioned **Release** (e.g., `my-shop-rev1`, `my-shop-rev2`). Multiple isolated releases of the same chart can coexist in one cluster.
4. **Repositories (Artifact Hub / Bitnami):**
   - Public or private chart repositories allow teams to install complex production stacks (Prometheus, Grafana, PostgreSQL, NGINX Ingress) in one command instead of writing hundreds of lines of YAML from scratch.
5. **Atomic Upgrades & One-Command Rollbacks:**
   - Helm tracks full release history inside the cluster, enabling safe incremental upgrades and instant rollback to any prior working revision if an update fails.
6. **Sub-Chart Dependency Management:**
   - A parent app chart can declare dependencies (like `redis` or `postgresql`) in `Chart.yaml`, and Helm fetches and installs the entire dependency tree together.

### 3. Visual Workflow & Helm vs. Raw `kubectl` Table

```text
[Helm Chart (templates/ + Chart.yaml)] + [values.yaml]
                  |
        (Helm Template Engine)
                  v
    [Rendered Kubernetes YAML] ---> [kubectl / K8s API Server] ---> [Tracked Release v1, v2...]
```

| Aspect | Raw `kubectl apply -f` | Helm Package Manager |
|---|---|---|
| **Configuration Reuse** | Manual YAML copy-paste per environment | Single Chart + `dev-values.yaml` / `prod-values.yaml` |
| **Release Tracking** | No built-in multi-file release versioning | Built-in revision history (`helm history`) |
| **Rollbacks** | Hard across ConfigMaps + Services + Deployments | Single command: `helm rollback <release> <rev>` |
| **Third-Party Apps** | Manually hunt & edit raw YAML manifests | Instant install from Artifact Hub / Bitnami |

### 4. Practical Example (Chart Structure & CLI Commands)
```text
mychart/
├── Chart.yaml          # Chart metadata (name, version, dependencies)
├── values.yaml         # Default parameter values (replicas: 2, tag: "1.0")
└── templates/
    ├── deployment.yaml # Templated Deployment ({{ .Values.replicas }})
    └── service.yaml    # Templated Service
```
```bash
helm repo add bitnami https://charts.bitnami.com/bitnami   # Add chart repository
helm install my-app ./mychart -f prod-values.yaml          # Install Release (Rev 1)
helm upgrade my-app ./mychart --set image.tag=2.0          # Upgrade Release (Rev 2)
helm history my-app                                        # Inspect revision history
helm rollback my-app 1                                     # Roll back cleanly to Rev 1
```

### 5. Advantages & Limitations
- **Advantages:** Drastically reduces YAML duplication, promotes modular reusable templates, manages app dependencies automatically, and simplifies upgrades/rollbacks.
- **Limitations:** Complex Go-template syntax inside large charts can be harder to debug (mitigated via `helm template --dry-run`), and poorly written charts can mask underlying Kubernetes resource changes.

### 6. Exam Memory Hook
- **Helm = Package Manager for Kubernetes** (`apt`/`yum` of K8s).
- **3 Core Terms:** **Chart** (templated package), **Values** (`values.yaml` overrides), **Release** (running deployed instance).
- **Workflow:** `Helm Chart → Templated YAML → K8s API → Tracked Release`.
- **Must-know Commands:** `helm install`, `helm upgrade`, `helm rollback`, `helm list`.""",
        "examTip": "Include the **`mychart/` directory tree**, the **`Chart + Values → Release`** workflow, and the exact **`install / upgrade / rollback`** CLI commands.",
    },
    {
        "id": "cont-16",
        "unitNumber": 5,
        "topics": ["Monitoring & Management Best Practices"],
        "coreRelevance": 9,
        "primaryQuestion": "What are the best practices for managing Docker containers and their monitoring?",
        "sources": [("Winter 2025", "Q.5 OR (a)")],
        "solution": """### 1. Introduction / Definition
Effective **Docker container management and monitoring** ensures containerized workloads stay lean, predictable, resource-bounded, and observable throughout their lifecycle. Following standardized operational best practices prevents disk exhaustion, silent application deadlocks, and untraceable production failures.

### 2. Detailed Explanation

#### A. Docker Container Management Best Practices
1. **One Concern (Process) Per Container:**
   - Run a single logical process per container (e.g., separate `web`, `worker`, and `db` containers) so each tier can scale, restart, and upgrade independently.
2. **Optimize Builds with Multi-Stage Dockerfiles & `.dockerignore`:**
   - Exclude `.git`, `node_modules`, and logs via `.dockerignore`, and use multi-stage builds to omit build tools from final images—keeping pulls fast and footprints minimal.
3. **Pin Explicit Image Tags (Never `:latest` in Prod):**
   - Reference immutable versions like `node:20.11-alpine` or SHA digests instead of `:latest` to avoid surprise breaking upstream changes.
4. **Enforce Resource Limits & Restart Policies:**
   - Cap CPU and memory (`--memory="512m" --cpus="1.0"`) to stop runaway memory leaks from crashing the host, and set `--restart=unless-stopped` for automatic recovery.
5. **Separate State via Named Volumes & Prune Stale Artifacts:**
   - Store database/upload files in named volumes (`-v db-data:/var/lib/mysql`) and periodically reclaim disk space with `docker system prune`.

#### B. Container Monitoring Best Practices
6. **Stream Logs to `stdout`/`stderr`:**
   - Avoid writing log files inside container layers; let Docker logging drivers (`json-file`, `fluentd`, `awslogs`) collect `stdout`/`stderr` streams reliably with log rotation (`max-size`, `max-file`).
7. **Implement `HEALTHCHECK` Instructions:**
   - Define a `HEALTHCHECK` command inside the `Dockerfile` so Docker detects frozen or deadlocked apps even when the container process hasn't exited.
8. **Aggregate Metrics & Logs Centrally:**
   - Use `docker stats` / `docker logs` for quick local checks, and **cAdvisor + Prometheus + Grafana** (metrics) alongside **ELK / Grafana Loki** (centralized logs) with automated alerting on OOMKills and restart spikes.

### 3. Summary Table & Hardened Run Command

| Category | Best Practice | Why It Matters |
|---|---|---|
| **Architecture** | One process per container | Independent scaling, isolation & clean restarts |
| **Images** | `.dockerignore` + Multi-stage + Pinned tags | Fast CI/pulls and deterministic deployments |
| **Runtime Stability** | `--memory`, `--cpus`, `--restart` | Prevents host OOM crashes and enables self-healing |
| **Health Visibility** | `HEALTHCHECK` + `stdout` log rotation | Detects app hangs and avoids filling host disk |
| **Observability** | Prometheus + Grafana + ELK/Loki | Tracks trends and alerts before outages hit users |

### 4. Practical Working Example
```dockerfile
# Dockerfile with HEALTHCHECK and lightweight pinned base
FROM python:3.12-alpine
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
HEALTHCHECK --interval=30s --timeout=3s CMD wget -qO- http://localhost:5000/health || exit 1
CMD ["python", "app.py"]
```
```bash
# Running with resource caps, restart policy, and log rotation
docker run -d --name api-svc `
  --memory="512m" --cpus="1.0" `
  --restart=unless-stopped `
  --log-opt max-size=10m --log-opt max-file=3 `
  -p 5000:5000 my-api:1.2.0

docker stats --no-stream api-svc    # Inspect live CPU/Memory/Network I/O
docker logs --tail 50 api-svc       # Inspect recent stdout logs
```

### 5. Operational Benefits
- **Benefits:** Prevents runaway containers from destabilizing shared hosts, guarantees predictable disk usage via log rotation, enables proactive alerting, and keeps production deployments repeatable.

### 6. Exam Memory Hook
- **Management:** *1 process/container, Multi-stage + `.dockerignore`, Pinned tags, Resource limits (`--memory`/`--cpus`), Named volumes + `prune`*.
- **Monitoring:** *Log to `stdout/stderr` + log rotation, `HEALTHCHECK`, `docker stats`, and **cAdvisor + Prometheus + Grafana / ELK***.""",
        "examTip": "Include a concrete `HEALTHCHECK` Dockerfile instruction and `docker run` flags (`--memory`, `--cpus`, `--restart`, `--log-opt max-size`) for full practical marks.",
    },
    {
        "id": "cont-17",
        "unitNumber": 5,
        "topics": ["Container Security & Image Scanning"],
        "coreRelevance": 9,
        "primaryQuestion": "How can you secure Docker images and manage vulnerabilities?",
        "sources": [("Winter 2025", "Q.5 OR (b)")],
        "solution": """### 1. Introduction / Definition
**Securing Docker images and managing vulnerabilities** is the practice of minimizing the software attack surface baked into container images, verifying image integrity and provenance, and continuously scanning image layers for **Common Vulnerabilities and Exposures (CVEs)** before and after deployment. Because every container inherits every package inside its image, security starts at the `Dockerfile`.

### 2. Detailed Explanation: 7 Key Image Security Controls

1. **Use Minimal, Official, Trusted Base Images:**
   - Start from verified official images (`Docker Official Images`) and pick slim variants (`alpine` or Google `distroless`). Fewer OS packages and no unnecessary shell (`sh`/`bash`) drastically reduce known CVEs.
2. **Adopt Multi-Stage Builds:**
   - Compile binaries and download build dependencies in a heavy `builder` stage, then copy *only* the compiled binary/artifacts into a tiny final runtime stage—leaving compilers, package managers, and source secrets out of production images.
3. **Never Run as `root` Inside the Container:**
   - By default, container processes run as `UID 0` (`root`). Always create and switch to an unprivileged user (`USER appuser`) in the `Dockerfile` so a compromise stays unprivileged.
4. **Prevent Secret Leakage in Image Layers:**
   - Every `RUN`, `COPY`, or `ENV` instruction creates a permanent cached layer readable via `docker history`. Never bake `.env` files, SSH keys, or passwords into images; use `.dockerignore` and BuildKit `--mount=type=secret` or runtime secrets.
5. **Pin Base Image Tags & Checksums:**
   - Pin specific immutable versions (`node:20.11.1-alpine` or `@sha256:...` digest) rather than mutable `:latest` tags to prevent supply-chain tampering.
6. **Automated Vulnerability Scanning (`Trivy` / `Docker Scout`):**
   - Integrate automated CVE scanners into CI/CD pipelines to fail builds whenever `HIGH` or `CRITICAL` vulnerabilities are detected in OS libraries or language dependencies (`pip`, `npm`).
7. **Image Signing & Continuous Rebuilding:**
   - Cryptographically sign trusted images using **Docker Content Trust (Notary)** or **Sigstore Cosign**, and regularly rebuild images on a schedule to pull upstream security patches.

### 3. Secure Multi-Stage `Dockerfile` & Scanning Workflow

```text
[Stage 1: Builder (node:20)] -> Compile/Bundle App
        | (Copy ONLY dist/ output)
        v
[Stage 2: Minimal Runtime (alpine/distroless + non-root USER)]
        |
        v
[Trivy / Docker Scout Scan] --(0 Critical CVEs)--> [Sign & Push to Private Registry]
```

```dockerfile
# --- Stage 1: Build Stage (discarded from final image) ---
FROM node:20-alpine AS builder
WORKDIR /build
COPY package*.json ./
RUN npm ci --only=production
COPY . .

# --- Stage 2: Hardened Minimal Runtime Stage ---
FROM node:20-alpine
WORKDIR /app
RUN addgroup -S appgrp && adduser -S appuser -G appgrp
COPY --from=builder --chown=appuser:appgrp /build /app
USER appuser
EXPOSE 3000
CMD ["node", "server.js"]
```

### 4. Practical Vulnerability Management Commands
```bash
# 1. Scan an image locally or in CI and fail on HIGH/CRITICAL CVEs
trivy image myapp:1.0 --severity HIGH,CRITICAL --exit-code 1

# 2. Scan using built-in Docker Scout CLI
docker scout cves myapp:1.0

# 3. Inspect image layer history to verify no secrets leaked
docker history --no-trunc myapp:1.0
```

### 5. Advantages & Operational Considerations
- **Advantages:** Cuts image sizes by 70–90%, prevents privilege-escalation attacks, stops vulnerable dependencies from reaching production, and enforces supply-chain trust.
- **Consideration:** Even secure images age over time as new CVEs are discovered—pair CI build gates with **continuous registry scanning** and automated base-image rebuild triggers.

### 6. Exam Memory Hook
- **Build Clean:** *Minimal/Distroless base + Multi-stage builds + `.dockerignore` + No hardcoded secrets*.
- **Run Least-Privilege:** *Always create and switch to non-root `USER`*.
- **Scan & Sign:** *Automated CVE scanning (`Trivy`, `Docker Scout`, `Snyk`) + Image Signing (`Cosign` / Docker Content Trust) + Regular rebuilds*.""",
        "examTip": "Include a **2-stage hardened `Dockerfile` with `USER appuser`** plus concrete CLI commands (`trivy image`, `docker scout cves`) for scanning vulnerabilities.",
    },
]
