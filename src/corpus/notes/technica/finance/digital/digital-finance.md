---
tags: [note, technica, finance, digital-finance, fintech]
---

# Digital Finance

> **Digital finance** is the technique family that represents money, claims and financial agreements in digital systems: cryptographic money, programmable platforms, tokens, distributed ledgers and the payment rails built on them.

> It is a shelf of [Finance Technique](/view.html?p=notes/technica/finance/readme.md), not a separate industry. The [Finance Sector](/view.html?p=notes/technica/production/industry/finance/readme.md) still owns the institutions, markets and products; this note owns the digital techniques through which those objects are issued, transferred and settled.

## Formulation

> How to think about digital finance? How to think about digital assets? How to think about digital currencies?

> Asset: Any resource with economic value that can be owned or controlled to generate future benefit.

> Money:  A generally accepted medium of exchange, unit of account, and store of value.

> Currency: A form of money issued by a government or authority that is widely accepted for payment within an economy.

> Security: A tradable financial instrument that represents ownership (equity), debt (bonds), or a contractual right (derivatives).

> Finance: The management, creation, and study of money, investments, and other financial instruments.

> Double Spending Problem: The risk that a digital currency can be spent more than once.

> Token: A digital representation of value, rights, or access on a blockchain.

> Digital Contract: Self-executing code stored on a blockchain that enforces rules automatically.

> Ledger: A record-keeping system that tracks ownership, balances, and transactions.

> Consensus Mechanism: A protocol that allows network participants to agree on the state of a distributed ledger.

> Liquidity: The ease with which an asset can be bought or sold without significantly affecting its price.

> Collateral: An asset pledged to secure a loan or backing for a digital token.

> Fungibility:  Property of an asset where each unit is interchangeable with another of the same type.

> **Ownership Model:** The rules and structure that determine who legally or effectively controls an asset, and how rights and responsibilities are allocated.

> **Governance Model:** The system of rules, processes, and decision-making structures that define how stakeholders influence, manage, and update a platform or asset ecosystem.

## Problem Space

> Which tools - exists? Which problems does digital finance - assets systems solved?

| Category | Description | Primary Use / Problem Solved | Case(s) |
| --- | --- | --- | --- |
| **Cryptographic Money** | First decentralized digital money using blockchain and proof-of-work. | Solves double-spending without central authority; digital scarcity. | **Bitcoin** |
| **Programmable Platforms** | Smart contract blockchain. | Programmable money and decentralized applications (DeFi, NFTs). | **Ethereum** |
| **Stable Value Instruments** | Tokens pegged to fiat value. | Mitigate volatility of crypto, enable digital dollar transactions. | **Stablecoins (USDC, DAI)** |
| **State-Issued Digital Money** | Digital fiat currency issued by central banks. | Provide digital legal tender, improve payment efficiency, reduce cash costs. | **CBDCs** |
| **Decentralized Finance (DeFi)** | Protocols for trading, lending, and borrowing without intermediaries. | Enable peer-to-peer financial services with transparency. | **Uniswap, Aave, MakerDAO** |
| **User Access Layer** | Interfaces to hold and transact digital assets. | Secure storage and user-friendly interaction with blockchains. | **Digital Wallets (MetaMask, Ledger, PayPal Crypto)** |
| **Payment Infrastructure** | FinTech payment rails. | Simplify commerce, bridge fiat and digital ecosystems. | **Stripe, Square, PayPal, Revolut** |
| **Cross-Border Settlement** | Optimized blockchain networks for transfers. | Reduce cost and time for international remittances. | **Ripple, Stellar** |
| **Unique Digital Assets** | Marketplaces for non-fungible tokens. | Enable trading of unique digital assets (art, identity, rights). | **NFT Platforms (OpenSea, Rarible)** |
| **Regulatory Technology (RegTech)** | Blockchain analytics & compliance platforms. | Solve AML/KYC, monitoring for fraud and illicit finance. | **Chainalysis, Elliptic** |
| **Asset Tokenization** | Infrastructure for creating tokens backed by real assets. | Increase liquidity and fractional ownership. | RealT, Masterworks, Polymath, INX,  |
| **Digital Transaction** | … | … | … |

## Technology Space

> *Which methods are used to implement digital money and asset systems, and what are they used for?*

| Method | Description | Use |
| --- | --- | --- |
| **Blockchain** | Distributed ledger that records transactions in immutable blocks. | Ensures trustless, tamper-resistant transaction history. |
| **Proof-of-Work (PoW)** | Consensus mechanism where nodes solve cryptographic puzzles to validate blocks. | Secures the network and prevents double-spending. |
| **Proof-of-Stake (PoS)** | Consensus mechanism where validators are chosen based on their stake in the network. | Provides energy-efficient security and block validation. |
| **Smart Contracts** | Self-executing code stored on a blockchain. | Automates agreements, payments, and decentralized applications. |
| **Multi-Signature Wallets** | Wallets requiring multiple signatures for a transaction. | Improves security and prevents single-point compromise. |
| **Token Standards (e.g., ERC-20, ERC-721)** | Predefined rules for creating fungible or non-fungible tokens. | Ensures interoperability and standardization of tokens. |
| **Cryptographic Hashing** | One-way functions that convert data into fixed-length output. | Secures transaction integrity and data verification. |
| **Public-Key Cryptography** | Uses key pairs (public/private) for signing and verifying transactions. | Ensures authentication, ownership, and privacy. |
| **Oracles** | External data feeds that supply smart contracts with off-chain information. | Connects blockchain applications to real-world data. |
| **Layer-2 Scaling (e.g., Lightning Network, Rollups)** | Protocols built on top of blockchains to increase transaction throughput. | Reduces fees and speeds up transactions without compromising security. |
| **Decentralized Storage (e.g., IPFS, Arweave)** | Distributed storage networks for storing data off-chain. | Ensures data availability and censorship resistance. |
| **RegTech / Compliance Tools** | Software for monitoring, reporting, and enforcing regulatory requirements. | Supports AML/KYC compliance and fraud detection. |

## History

| **Year** | **Title** | **Authors** | **Significance** |
| --- | --- | --- | --- |
| 2008 | **Bitcoin: A Peer-to-Peer Electronic Cash System** | Satoshi Nakamoto | Introduced Bitcoin, the first decentralized cryptocurrency and blockchain. |
| 2013 | **Ethereum White Paper: A Next-Generation Smart Contract and Decentralized Application Platform** | Vitalik Buterin | Proposed Ethereum, a blockchain platform for smart contracts and dApps. |
| 2015 | **The Bitcoin Backbone Protocol: Analysis and Applications** | Juan Garay, Aggelos Kiayias, Nikos Leonardos | Formalized the security and properties of Bitcoin's blockchain protocol. |
| 2016 | **On Scaling Decentralized Blockchains** | Vitalik Buterin, et al. | Discussed scalability challenges and solutions for blockchain networks. |
| 2017 | **Proof of Stake vs. Proof of Work** | Vitalik Buterin | Compared Proof of Stake (PoS) and Proof of Work (PoW) consensus mechanisms. |
| 2018 | **Bitcoin-NG: A Scalable Blockchain Protocol** | Ittay Eyal, Adem Efe Gencer, Emin Gün Sirer | Proposed Bitcoin-NG, a scalable blockchain protocol. |
| 2018 | **The Honey Badger of BFT Protocols** | Andrew Miller, et al. | Introduced a Byzantine Fault Tolerance (BFT) protocol for asynchronous networks. |
| 2019 | **Libra White Paper: An Introduction to Libra** | Facebook (now Meta) | Proposed Libra (now Diem), a global stablecoin and blockchain payment system. |
| 2020 | **Ethereum 2.0: The Road to Serenity** | Ethereum Foundation | Outlined the roadmap for Ethereum 2.0, transitioning to Proof of Stake (PoS). |
| 2021 | **Decentralized Finance (DeFi): On Blockchain- and Smart Contract-Based Financial Markets** | Fabian Schär | Analyzed the rise of DeFi and its implications for traditional finance. |
| 2022 | **The Merge: Ethereum's Transition to Proof of Stake** | Ethereum Foundation | Documented Ethereum's transition from PoW to PoS, known as "The Merge." |
| 2023 | **Central Bank Digital Currencies (CBDCs): Foundational Principles and Core Features** | IMF, World Bank, and BIS | Explored the design and implementation of CBDCs globally. |


## References

- https://github.com/bitcoin/bitcoin
- https://en.wikipedia.org/wiki/Fintech
- https://github.com/ethereum
- https://en.wikipedia.org/wiki/Cryptocurrency
- https://en.wikipedia.org/wiki/Financial_services
- https://en.wikipedia.org/wiki/Automated_clearing_house
- https://en.wikipedia.org/wiki/Andreas_Antonopoulos
- https://ethereum.org/en/developers/docs/
- https://ocw.mit.edu/courses/15-s08-fintech-shaping-the-financial-world-spring-2020/
- A brief survey of Cryptocurrency systems
[https://ieeexplore.ieee.org/abstract/document/7906988](https://ieeexplore.ieee.org/abstract/document/7906988)
- Schueffel, Patrick. "Taming the beast: A scientific definition of fintech." Journal of Innovation Management 4.4 (2016): 32-54.
- Gai, Keke, Meikang Qiu, and Xiaotong Sun. "A survey on FinTech." Journal of Network and Computer Applications 103 (2018): 262-273.
Gai, K., Qiu, M., & Sun, X. (2018). A survey on FinTech.
- Boot, Arnoud, et al. "Fintech: what’s old, what’s new?." Journal of financial stability 53 (2021): 100836.
- Pay To Win: Cheap, Crowdfundable, Cross-chain Algorithmic Incentive Manipulation Attacks on PoW Cryptocurrencies
[https://eprint.iacr.org/2019/775.pdf](https://eprint.iacr.org/2019/775.pdf)
- https://www.youtube.com/watch?v=T_lksNjxupk&list=PLJyNsF8K8NPSUIf8ljSdnToo0HMBzHziz
- https://www.youtube.com/@aantonop/videos
- https://en.wikipedia.org/wiki/Electronic_funds_transfer
- https://github.com/csiglab/Arbitriologia/blob/main/docs/Technical%20Knowledge/Technology%20Catalog/Financial%20Technology%20(Fintech).md
