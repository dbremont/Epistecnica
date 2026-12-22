---
tags: [note, technica, finance, fintech, cryptocurrency]
---

# Bitcoin

> The **Bitcoin system** is a **distributed consensus system** and **peer-to-peer (P2P) network** that operates as a **replicated state machine**, where all participating nodes maintain a synchronized copy of the  blockchain—a decentralized and immutable ledger. The system employs **Proof of Work (PoW)** as its **Byzantine fault-tolerant consensus mechanism**, ensuring agreement on the state of the blockchain even in the presence of malicious actors. Nodes in the network perform **homogeneous functions** (e.g., transaction and block validation), while specialized roles such as **miners** (who create new blocks) and **light nodes** (which rely on full nodes for verification) introduce a hierarchical structure. The system’s design emphasizes **decentralization**, **security**, and **resilience**, enabling trustless and permissionless transactions without the need for a central authority.

> **Merkle Tree**:  A data structure used to efficiently verify transaction integrity.

> **Blockchain**: A decentralized, public ledger that records all Bitcoin transactions.

> **Transactions**:  Data structures that represent the transfer of Bitcoin between addresses.

> **Cryptographic Keys:** Public and private keys used to secure transactions and ownership.

> Nodes: Computers that participate in the Bitcoin network by validating and relaying transactions.

> Miners: Specialized nodes that compete to add new blocks to the blockchain.

> **Proof of Work (PoW):** A consensus mechanism that requires computational effort to validate transactions and create new blocks.

> **Wallets:**  Software or hardware that stores cryptographic keys and interacts with the Bitcoin network.

> **Network Protocol:** The peer-to-peer (P2P) protocol that enables communication between nodes.

> **Scripting Language:** A simple programming language used in Bitcoin transactions.

> **Block Structure:** The format of a block in the blockchain.

> **Merkle Tree:**  A data structure used to efficiently verify transaction integrity.

> **Blockchain Explorers**: Websites like [Blockchain.com](https://www.blockchain.com/explorer) or [Blockstream.info](https://blockstream.info/) allow you to view the blockchain and confirmations.

> **Bitcoin Core**: Running a full node lets you participate in the consensus process.

QA:`

- How the bitcoin network
- Which are the compile binaries?
- How to build a private test network?
- How to build a production network?
- What are the levels privacy that the network have? [https://en.bitcoin.it/wiki/Privacy](https://en.bitcoin.it/wiki/Privacy)
- What is a wallet?
- Which are the levels of agreement needed in order to make the network viable?
- Can a wallet be completely anonymous?
- What is the lifecycle of a transaction?
- How many types of nodes are in a bitcoin network?
- GPU Mining Economics

```jsx
Study Plan:

Layer 5  Application
          Blockchain
          DHT
          Chat
          Consensus

Layer 4  Overlay Network
          Discovery
          Routing
          Membership
          Gossip

Layer 3  Transport
          TCP
          UDP
          QUIC

Layer 2  Virtual Network
          Linux bridge
          NAT
          Firecracker TAP devices

Layer 1  Virtual Machines
          Firecracker microVMs
```

## Architecture

| **Component** | **Description** |
| --- | --- |
| **1. Blockchain** | The decentralized ledger that records all Bitcoin transactions and blocks. |
| **2. Wallet** | Manages private keys, addresses, and transactions for sending/receiving Bitcoin. |
| **3. Network Layer** | Handles peer-to-peer (P2P) communication between nodes. |
| **4. Consensus Mechanism** | Implements Proof of Work (PoW) and ensures agreement on the state of the blockchain. |
| **5. Mining** | Validates transactions and creates new blocks (optional in Bitcoin Core). |
| **6. Mempool** | A pool of unconfirmed transactions waiting to be included in a block. |
| **7. RPC (Remote Procedure Call)** | Allows external applications to interact with Bitcoin Core via APIs. |
| **8. GUI (Graphical User Interface)** | Provides a user-friendly interface for managing the node and wallet. |
| **9. Command-Line Interface (CLI)** | Allows advanced users to interact with Bitcoin Core via commands. |
| **10. Database** | Stores blockchain data, wallet information, and other metadata. |
| **11. Scripting Engine** | Executes Bitcoin scripts (e.g., for transaction validation). |
| **12. UTXO Set** | Tracks Unspent Transaction Outputs (UTXOs) to determine spendable balances. |
| **13. Logging and Debugging** | Provides tools for monitoring and troubleshooting the node. |
| **14. Configuration Files** | Stores settings and preferences for the Bitcoin Core software. |
| **15. Seed Nodes** | Hardcoded nodes that help new nodes bootstrap their connection to the network. |

---

### **Key Features of Bitcoin Core**

1. **Full Node**: Bitcoin Core downloads and validates the entire blockchain, ensuring full decentralization and security.
2. **Wallet Functionality**: Users can create and manage Bitcoin wallets, including generating addresses and signing transactions.
3. **Network Participation**: Bitcoin Core relays transactions and blocks to other nodes, contributing to the network's health.
4. **Customizability**: Advanced users can configure Bitcoin Core via command-line options or configuration files.
5. **Open Source**: Bitcoin Core is open-source software, allowing anyone to review, modify, and contribute to its development.

---

### **How Bitcoin Core Works**

1. **Blockchain Sync**: When first launched, Bitcoin Core downloads and verifies the entire blockchain (over 400 GB as of 2023).
2. **Transaction Validation**: Each transaction is checked for validity (e.g., correct signatures, no double-spending).
3. **Block Validation**: Each block is verified to ensure it follows Bitcoin's consensus rules.
4. **Mempool Management**: Valid transactions are stored in the mempool until they are included in a block.
5. **Peer Communication**: Bitcoin Core connects to other nodes to share transactions and blocks.

---

### **Use Cases**

| **Use Case** | **Description** |
| --- | --- |
| **Full Node Operation** | Running a full node to support the Bitcoin network and validate transactions. |
| **Wallet Management** | Managing Bitcoin addresses, private keys, and transactions. |
| **Development** | Building Bitcoin-based applications using Bitcoin Core's RPC and APIs. |
| **Research** | Studying Bitcoin's protocol and blockchain data. |

---

This table provides a comprehensive overview of the **architecture** of Bitcoin Core and its key components. Let me know if you'd like further details! 😊

## Network Layer

> The peer-to-peer (P2P) communication protocol that connects nodes.

> **Full Nodes**: These nodes store the entire blockchain and validate all transactions. They independently verify the rules of Bitcoin and ensure that no invalid transactions or blocks are added to the blockchain.

> **Light Nodes (SPV Nodes)**: These nodes only store a subset of the blockchain and rely on full nodes to verify transactions. They don’t validate the entire history but instead only check the headers of blocks.

> **Mining Nodes**: These are specialized nodes that not only maintain the blockchain but also work to mine new blocks by solving cryptographic puzzles.

### Network Discovery

> **Bitcoin Network Discovery** refers to the process by which nodes in the Bitcoin network find and connect to other nodes.

> **Hardcoded Seed Nodes:** Bitcoin Core (the reference implementation of Bitcoin) includes a list of **hardcoded seed nodes**. These seed nodes are maintained by the Bitcoin Core development team and provide initial connections for new nodes.

> **DNS Seeds** Bitcoin Core also uses **DNS seeds**, which are domain names that resolve to a list of IP addresses of active Bitcoin nodes. Examples of DNS seeds include: `seed.bitcoin.sipa.be`, `dnsseed.bluematt.me`, `dnsseed.bitcoin.dashjr.org`, …

> **Peer Discovery:**  Once a node connects to the initial seed nodes, it begins the process of discovering additional peers:
- **Address Propagation**: Nodes share lists of known peers (IP addresses and port numbers) with each other.
- **Peer Exchange:**  Nodes continuously exchange peer information to maintain an up-to-date list of active peers.

## **Consensus Mechanism**

> **Consensus Mechanism:**  Rules that ensure all nodes agree on the state of the blockchain.

> The **consensus mechanism** is the process by which nodes  in a decentralized network agree on the state of the system (e.g., the
validity of transactions and the order of blocks in a blockchain). In  Bitcoin, the consensus mechanism ensures that all participants in the
network have a consistent view of the blockchain, even in the presence  of malicious actors.

> **Proof of Work (PoW):**  Miners compete to solve a computationally difficult puzzle (finding a hash below a target value). The first miner to solve the puzzle gets to add a  new block to the blockchain and is rewarded with newly minted Bitcoin  and transaction fees.

> **Longest Chain Rule:** Nodes always consider the **longest valid chain** as the correct version of the blockchain. This rule ensures that all participants agree on the order of transactions and blocks.

> **Difficulty Adjustment:**  The difficulty of the PoW puzzle is adjusted every **2016 blocks** (approximately every 2 weeks) to maintain an average block time of **10 minutes**.

**Block Validation:**

- Nodes validate each block by checking:
    - The PoW solution.
    - The validity of all transactions in the block.
    - The block's connection to the previous block (via the previous block's hash).

### **Steps in Bitcoin's Consensus Mechanism**

1. **Transaction Propagation**:
    - Users broadcast transactions to the network.
    - Nodes validate and relay transactions to other nodes.
2. **Block Creation**:
    - Miners collect valid transactions from the mempool (pool of unconfirmed transactions).
    - They create a block by solving the PoW puzzle.
3. **Block Propagation**:
    - The miner who solves the puzzle broadcasts the new block to the network.
    - Nodes validate the block and add it to their copy of the blockchain.
4. **Consensus**:
    - Nodes follow the **longest chain rule** to determine the valid blockchain.
    - If two miners solve the puzzle simultaneously (creating a fork), nodes
    will eventually converge on the longest chain as more blocks are added.
5. **Finality**:
    - Transactions are considered **confirmed** once they are included in a block.
    - Each subsequent block added on top increases the transaction's **finality** (irreversibility).

## Ownership Model

## **Transaction System**

> Handles the creation, validation, and propagation of transactions.

### Transaction Confirmation

QA:

- When the transaction is added to the block chain? or  How transaction are confirmed?
- How money is transfer trhought the network?
- …

Validation:

-

Block Creation / Confirmation:

> Confirmation is not verification. Confirmation is of the order of transactions.
1. In the Bitcoin network, a transaction begins when the sender creates a transaction containing inputs (references to unspent outputs from previous transactions), outputs (recipient's address and amount), and a digital signature to prove ownership.
2. This transaction is broadcast to the network, where **nodes validate it by checking the signature, ensuring no double-spending, and verifying that the inputs are valid.**
3. **Miners then select valid transactions from the pool**, group them into a block, and compete to solve a cryptographic puzzle (**Proof of Work**) to add the block to the blockchain. Once added, the transaction is confirmed, and as more blocks are mined on top of it, the transaction becomes more secure. **The recipient can now see and use the Bitcoin**, which is recorded in the blockchain as part of the immutable ledger.

## Mining System

> The process of creating new blocks and securing the network.

## **Wallet System**

> Manages cryptographic keys and interacts with the Bitcoin network.

## **Block Propagation**

> The mechanism for broadcasting new blocks to the network.

## **Scripting Engine**

> Executes basic scripts to enable transaction logic.

## **Memory Pool (Mempool)**

> A temporary storage area for unconfirmed transactions.

## **Difficulty Adjustment**

> Dynamically adjusts mining difficulty to maintain consistent block times.

## **Fork Management**

> Handles protocol upgrades and chain splits.

## **Data Storage**

> Manages the storage and retrieval of blockchain data.

## **Security**

> Protects the network from attacks and ensures data integrity.
- What percentage of honest (non-malicious) nodes is required for the Bitcoin network to function securely and maintain consensus?”
- What is the relation of bitcoin nodes honestry distribution with the overrall system cost structure?

| **Attack Type** | **How It Works** | **Impact** | **Resources Required** |
| --- | --- | --- | --- |
| **51% Attack** | An attacker controls more than 50% of the network's hash rate. | - Double-spend coins.<br>- Exclude or modify transactions.<br>- Disrupt consensus. | >50% of the total hash rate (extremely expensive). |
| **Sybil Attack** | An attacker creates many fake nodes to overwhelm the network. | - Disrupt transaction propagation.<br>- Isolate honest nodes. | Majority of nodes in the network (difficult). |
| **Eclipse Attack** | An attacker isolates a specific node or set of nodes from the rest of the network. | - Manipulate the victim's view of the blockchain.<br>- Double-spend or censor transactions. | Control over victim's connections (significant resources). |
| **Selfish Mining** | A miner withholds newly mined blocks to gain an unfair advantage. | - Earn disproportionate block rewards.<br>- Disrupt network fairness. | 25-30% of the total hash rate. |
| **Double-Spending Attack** | An attacker spends the same Bitcoin twice by creating conflicting transactions. | - Defraud merchants or exchanges.<br>- Undermine trust in the network. | 10-20% of the total hash rate and exploit latency. |
| **Network Partition Attack** | The network is split into isolated segments, causing a temporary fork. | - Create confusion and disrupt consensus.<br>- Potentially double-spend coins. | Significant control over nodes or hash rate. |
| **Transaction Malleability** | An attacker alters the transaction ID before it is confirmed. | - Disrupt payment tracking.<br>- Cause issues for wallets and exchanges. | Moderate technical knowledge. |
| **Finney Attack** | A miner pre-mines a block with a transaction but delays broadcasting it. | - Double-spend coins in a limited scenario. | Control over mining power and timing. |
| **Race Attack** | An attacker sends conflicting transactions to different nodes simultaneously. | - Double-spend coins in a limited scenario. | Exploit network latency and timing. |
| **Dusting Attack** | An attacker sends tiny amounts of Bitcoin to many addresses to track activity. | - Compromise user privacy.<br>- Link addresses to real-world identities. | Small amounts of Bitcoin and technical knowledge. |

## **APIs and Libraries**

> Tools for developers to interact with the Bitcoin network.

## Naming Schemes

## Blockchain Ledger

## Node Discovery

Yes. This is a very good way to think about it.

People often say "Bitcoin is a P2P network," but from a distributed systems perspective, there are **two distinct layers**:

1. **The communication layer** (P2P network)
2. **The network membership/discovery layer** (a dynamic propagation process)

The second one is much closer to what is studied in **complex networks** and **epidemic algorithms**.

## Layer 1: P2P Communication Graph

At any instant, the network looks like a graph:

```
      A
    / | \
   B  C  D
  / \     \
 E   F     G
```

Each edge is an active TCP connection.

A node only communicates with its neighbors.

---

## Layer 2: Discovery Graph

Discovery is a **distributed information propagation problem**.

Each node has incomplete knowledge.

For example:

```
Node A knows

B
C
D
H
L
M
```

Node B knows

```
A
C
X
Y
Z
```

Node C knows

```
A
B
R
S
T
```

There is **no global directory**.

The global network topology emerges from the union of all these partial views.

---

## Discovery is Information Diffusion

Suppose a new node appears.

```
New Node N
      │
      ▼
connects to A
```

Only A knows about N.

Later,

```
A ----> B

"I know N."
```

Later,

```
B ----> D

"I know N."
```

Later,

```
D ----> G

"I know N."
```

Knowledge propagates through the graph.

This is almost identical to:

- epidemic spreading
- rumor spreading
- gossip protocols
- information cascades

The object being propagated is simply:

```
(IP Address,
 Port,
 Services,
 Timestamp)
```

---

## Every Node Maintains a Local Model

You can think of each node as maintaining a local estimate of the global network.

```
Global Network

unknown
```

Node A's estimate

```
{
A
B
C
D
...
}
```

Node B's estimate

```
{
A
E
F
G
...
}
```

These estimates are constantly exchanged.

This is a classic **distributed state convergence** problem.

---

## This is Studied in Distributed Systems

There is actually a whole research area devoted to this.

The abstraction is often called a **Peer Sampling Service (PSS)**.

Each node maintains a small, random sample of the network.

Algorithms include:

- Cyclon
- HyParView
- SCAMP
- Newscast
- Plumtree
- T-Man

Bitcoin's address manager isn't exactly one of these algorithms, but it serves a similar purpose: maintaining a diverse, evolving set of candidate peers from partial information.

---

## From a Complex Networks Perspective

If you're thinking in terms of graph theory, discovery can be viewed as a process operating on **two graphs simultaneously**:

```
Physical Connectivity Graph

A────B────C────D
│         │
E─────────F
```

and

```
Knowledge Graph

A knows {B,C,D,E}

B knows {A,F,G}

C knows {A,H,I}

...
```

The second graph evolves over time.

As nodes exchange addresses, the knowledge graph converges toward a broader representation of the underlying connectivity graph.

---

This is why many distributed systems researchers describe modern P2P systems not simply as "peer-to-peer networks," but as **self-organizing overlay networks**. The overlay isn't just the TCP connections—it includes a continuously evolving distributed knowledge of network membership, maintained through decentralized propagation algorithms. Bitcoin is one instance of this broader class of systems.

## References

- https://github.com/bitcoin/bitcoin
- https://bitnodes.io/
- https://bitcoincore.academy/
- https://bitcoincore.org/
- https://en.wikipedia.org/wiki/Bitcoin
- https://lightning.network/
- https://bitcoin.org/en/development
- https://en.wikipedia.org/wiki/Bitcoin_protocol
- https://developer.bitcoin.org/devguide/index.html
- https://bitcoin.stackexchange.com/questions/120038/how-does-mining-verify-a-transaction
- https://stackoverflow.com/questions/47601999/how-to-understand-transaction-verification-in-blockchain?rq=3
- [https://www.khanacademy.org/economics-finance-domain/core-finance/money-and-banking/bitcoin/v/bitcoin-what-is-it](https://www.khanacademy.org/economics-finance-domain/core-finance/money-and-banking/bitcoin/v/bitcoin-what-is-it)
- https://en.wikipedia.org/wiki/History_of_bitcoin
- https://www.youtube.com/playlist?list=PLGIz-blhWiP80wXffE1nDQz_BKMhUSBDF
- https://en.wikipedia.org/wiki/Bitcoin_scalability
- https://bitcoin.stackexchange.com/questions/128048/the-ever-growing-bitcoin-blockchain-size
- https://www.bartoszsypytkowski.com/hyparview/
- https://blockchair.com/bitcoin
- https://bitaps.com/
- https://btcmempool.org/
