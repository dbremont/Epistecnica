---
tags: [note, epistemica, representation, production, economic-complexity]
---

# Abstract Product Space

> Let's denote the set of products the  The **abstract product space**.

> Let's denote  a given geometry on that space  (connection and structure over two products) - a `product space`.

## Structure

> Which kind of connection, can yield a product space?

| Relation Type | Description | Mathematical Representation |
|---|---|---|
| **Similarity** | Connects products according to the degree of similarity between their properties, characteristics, or attributes. | Similarity function \(s(p_i,p_j)\) |
| **Distance** | Establishes distances between products according to a defined set of dimensions or characteristics. | Metric \(d(p_i,p_j)\) |
| **Technological Relatedness** | Connects products according to the overlap or proximity of their underlying technologies, techniques, engineering knowledge, and technical capabilities. | Relatedness function \(r(p_i,p_j)\) |
| **Input–Output (Dependency Graph)** | Connects products according to their relationships as intermediate inputs and outputs in production processes. | Directed weighted graph |
| **Complementarity** | Connects products that can be jointly employed, consumed, or produced, where their combination generates additional utility or productive value. | Complementarity function \(c(p_i,p_j)\) |
| **Substitutability** | Connects products that can substitute for one another in consumption or production. | Cross-price elasticity of substitution \(\sigma_{ij}\) |
| **Competition** | Connects products competing for the same markets, consumers, resources, or productive opportunities. | Competition function \(k(p_i,p_j)\) |
| **Hierarchical** | Establishes hierarchical relationships between products according to classifications, taxonomies, or levels of abstraction. | Partial order \(\preceq\) |
| **Spatial** | Establishes positional relationships between products within a multidimensional space according to selected attributes. | Vector embedding \(x_i\in\mathbb{R}^n\) |
| **Transition** | Connects products according to the possibility, feasibility, or difficulty of transitioning from producing one product to another. | Transition matrix \(T_{ij}\) |
| **Co-occurrence** | Connects products that tend to be produced, exported, consumed, or developed together. | Co-occurrence matrix \(C_{ij}\) |
| **Genealogical** | Connects products according to historical derivation, technological descent, or the evolution of product families. | Directed graph / genealogy |

## Space Structure

| Structural property | Description |
|---|---|
| Heterogeneity | Products differ in their technical requirements, material inputs, production processes, and knowledge requirements. |
| Dependency | Productive activities depend on other industries, intermediate goods, machinery, materials, and infrastructure. |
| Complementarity | Certain productive elements must be combined to enable particular production processes. |
| Hierarchy | Some productive capabilities are foundational and enable numerous downstream industries, while others are highly specialized. |
| Connectivity | Products and industries are connected through shared capabilities, inputs, machinery, technical knowledge, and production relationships. |
| Modularity | Certain combinations of productive elements form reusable technical and productive modules. |
| Asymmetry | Moving from one productive configuration to another is not necessarily equally difficult in both directions. |
| Dynamism | Scientific discoveries, technological development, investment, and industrial learning continually modify the structure. |

## Capabilty Produce Space

> The **product space** is a network representation of the economy in which each node is a product and two products are linked when they require similar capabilities. A country's position in the network — which products it already exports competitively and how densely they are surrounded by related ones — predicts what it is likely to be able to produce next. It is the operational map behind the claim that economies diversify into what is **nearby**, and that the shape of the map, not only the amount of capital or education, conditions the path of [structural transformation](/view.html?p=notes/social/collective/governance/domain/production/structural-transformation.md).

> The concept belongs to the [economic complexity](/view.html?p=notes/epistemica/complexity/economic-complexity.md) family and is the best-known model in the [economic diversification](/view.html?p=notes/social/collective/governance/domain/production/diversification/economic-diversification.md) literature. Its central insight is path dependence: a productive structure is a set of capabilities, capabilities are cumulative, and the next step is constrained by the steps already taken.

### The idea

A product is not made by one factor but by a combination of capabilities — machines, skills, suppliers, tacit routines, institutions. Those capabilities are largely **not observable**: no statistic records "the ability to run a dye house" or "a supplier base for precision fasteners". What is observable is what a country manages to sell abroad at competitive prices, and from that pattern the capabilities are inferred (Hidalgo & Hausmann 2009).

The inference rests on a simple regularity: countries rarely export one isolated sophisticated product; they export bundles of related ones. If a country is competitive in cotton shirts and cotton yarn but not in industrial machinery, the reasonable reading is that it has textile capabilities and lacks engineering ones. The product space is the map of those bundles, and proximity is the measure of how much capability two products share.

### How it is built

The standard construction (Hausmann & Klinger 2006; Hidalgo et al. 2007) has three steps.

**1. Revealed comparative advantage.** A country is treated as competitive in a product when its export share in that product exceeds the world average — the Balassa index:

$$RCA_{cp} = \frac{x_{cp} / \sum_p x_{cp}}{\sum_c x_{cp} / \sum_{cp} x_{cp}}$$

with $M_{cp} = 1$ when $RCA_{cp} \ge 1$ and $M_{cp} = 0$ otherwise.

**2. Proximity between products.** The relatedness of two products is the minimum of the conditional probabilities that a country exports one given that it exports the other:

$$\phi_{pp'} = \min\left\{P(M_{cp}=1 \mid M_{cp'}=1),\; P(M_{cp'}=1 \mid M_{cp}=1)\right\}$$

Two products are close when the same countries tend to export both. Proximity is therefore a statement about co-occurrence, not about a known production process.

**3. Density around a country.** The density of product $p$ for country $c$ is a weighted average of the proximities between $p$ and the products the country already exports:

$$\omega_{cp} = \frac{\sum_{p'} \phi_{pp'} M_{cp'}}{\sum_{p'} \phi_{pp'}}$$

A high density means that the country already has most of the capabilities the product needs; the empirical finding is that density predicts entry, and that countries move to nearby products far more often than to distant ones.

The resulting network is visualised as the familiar map: products as nodes, proximity as edge length, with countries' competitive baskets highlighted on it.

### The shape of the space

The space is not evenly connected. It has a **dense core** — machinery, chemicals, metals, electronics, vehicles — where products are close to many others and a step in any direction is possible, and a **sparse periphery** — agriculture, raw materials, simple garments, extractive products — where products are few and far apart. The core is where the [cluster](/view.html?p=notes/social/collective/governance/domain/production/cluster/cluster.md) of capabilities and the high-complexity products sit; the periphery is where a country with a narrow basket starts.

Two consequences follow, and both are empirical claims rather than logical ones:

- **Diversification is local.** Most successful entries are to products with high density; the probability of jumping to a distant product is low. This is the product-space version of path dependence.
- **Position is sticky.** Two countries with the same income but different positions in the space have different growth prospects; the one in the dense core has more adjacent options. The complexity index built on the same matrix was shown to predict growth better than standard measures in the original work (Hidalgo & Hausmann 2009; Hausmann & Hidalgo 2011).

## Reading it for policy

The policy use is the identification of **strategic bets**: products that are close enough to the existing basket to be feasible (high density) and complex enough to be worth entering (high PCI). The *Atlas of Economic Complexity* turned the method into a public tool, and the European Union's smart specialisation approach — the "relatedness density" used to screen regional priorities — is the same logic applied to regions rather than countries.

The critical distinction is between **nudging** and **jumping**. Nudging is the product-space prediction: move to the nearest complex product, build the capability, repeat. Jumping is what Korea did in shipbuilding and heavy industry, what Finland did in electronics, and what Ireland did through FDI-led pharmaceuticals and software: a deliberate move to a distant product, financed by the state or by foreign firms, that the local basket did not make likely. The product space describes the gradient; it does not forbid a jump, but it predicts that jumps require an external capability source — capital, multinationals, migration, or a very determined state.

## Uses beyond exports

The same construction is applied to other capability spaces:

- **Technology space** — patents as nodes, co-classification as proximity; predicts the direction of inventive activity.
- **Industry space** — industries as nodes, co-location and input–output links as proximity; the regional version.
- **Occupation space** — occupations as nodes, skill similarity as proximity; predicts worker transitions and the geography of labour.
- **Research space** — scientific fields as nodes, co-authorship or citation as proximity.

The method is general because the underlying object is general: any productive activity is a bundle of capabilities, and any bundle can be mapped.

## Critique

- **It is a correlational map.** Proximity is inferred from co-exporting, not from a measured production function; two products can be close in the data for reasons unrelated to shared capability (common raw material, common trade route, common firm).
- **It is an export space.** Services, foreign direct investment, intra-firm trade, and production for the domestic market are poorly represented; a country can have capabilities that its trade statistics do not reveal.
- **The data are fragile.** Trade classifications change, re-exports distort the basket, and small countries have noisy data; the network is a snapshot that is redrawn every year.
- **Predictive power is modest.** Density predicts entry better than chance, but the variance explained is limited and the growth-prediction results have been contested; the product space is a useful prior, not a forecast.
- **The policy reading can become deterministic.** "You can only do what is nearby" is a description of the gradient, not a law of nature; the long jumps above are the counter-evidence, and they are frequent enough to matter.
- **Capabilities are a metaphor made operational.** The theory says capabilities are the unit; the data measure their shadow. That is acceptable for a prior and dangerous as a certainty.

## Abstract Product space and its neighbours

| Concept | Relation |
| --- | --- |
| [Economic complexity](/view.html?p=notes/epistemica/complexity/economic-complexity.md) | The family of measures (ECI, PCI, fitness) computed from the same country–product matrix; the product space is its network representation |
| [Economic diversification](/view.html?p=notes/social/collective/governance/domain/production/diversification/economic-diversification.md) | The process the product space is used to predict and guide |
| [Structural transformation](/view.html?p=notes/social/collective/governance/domain/production/structural-transformation.md) | The long-run change in the productive structure that movement through the space produces |
| [Production upgrading](/view.html?p=notes/social/collective/governance/domain/production/upgrading.md) | The firm-level version of the same move: better products, better processes |
| [Technical Product Cycle](/view.html?p=notes/social/collective/governance/domain/production/technical-product-cycle.md) | The time axis of the same move: which products are at which stage, and where a generation boundary makes an adjacent product enterable |
| [Cluster](/view.html?p=notes/social/collective/governance/domain/production/cluster/cluster.md) | Geographic co-location of related firms; the product space is the *product* analogue of the cluster, not the same object |
| Value chain | Sequential transformation of a good; the product space is a network of final products, not a sequence of stages |
| Supply chain | Flows of inputs between firms; the product space abstracts from who trades with whom |
| Related variety | Regional diversification into cognitively related industries; the regional cousin of product proximity |

## QA

### How to create a compress a product space representation?

| Class | Technique | Description | Mathematical Representation | Evaluation |
|---|---|---|---|---|
| **Linear Dimensionality Reduction** | Principal Component Analysis (PCA) | Reduces dimensionality by identifying orthogonal linear combinations of observed variables that explain the greatest variance. | \(Z=XW_k\) | Effective for linear dimensionality reduction; does not necessarily preserve product relationships or reveal generative dimensions. |
| **Latent Factor Modeling** | Factor Analysis | Identifies latent factors that explain correlations among observed product attributes. | \(X=\Lambda F+\epsilon\) | Useful for discovering underlying dimensions; depends on assumptions about latent factors and observed variables. |
| **Matrix Factorization** | Non-negative Matrix Factorization (NMF) | Decomposes a product-attribute matrix into lower-dimensional non-negative components. | \(X\approx WH\) | Useful for identifying recurring combinations of product characteristics and technical elements. |
| **Distance-Based Dimensionality Reduction** | Multidimensional Scaling (MDS) | Constructs a low-dimensional representation that preserves pairwise distances between products. | \(\min_Z\sum_{i,j}(d_{ij}-\|z_i-z_j\|)^2\) | Directly preserves distance relationships; computationally demanding for large product sets. |
| **Nonlinear Dimensionality Reduction** | Kernel PCA | Applies nonlinear transformations through kernel functions before performing dimensionality reduction. | \(K_{ij}=k(x_i,x_j)\) | Captures nonlinear relationships that conventional PCA cannot represent. |
| **Nonlinear Dimensionality Reduction** | Autoencoders | Learns compressed latent representations by encoding product attributes into a smaller-dimensional space and reconstructing them. | \(z=f_\theta(x),\;\hat{x}=g_\phi(z)\) | Captures complex nonlinear patterns; reconstruction accuracy does not guarantee preservation of meaningful product relationships. |
| **Probabilistic Representation Learning** | Variational Autoencoders (VAE) | Learns probabilistic latent representations of products, allowing the generation of new configurations. | \(q_\phi(z\mid x),\;p_\theta(x\mid z)\) | Useful for generative modeling and exploring possible product configurations; depends on model assumptions and training quality. |
| **Nonlinear Dimensionality Reduction** | UMAP | Constructs a low-dimensional representation that attempts to preserve local neighborhood relationships. | Fuzzy simplicial set optimization | Effective for visualizing nonlinear product neighborhoods; global distances may not be meaningful. |
| **Nonlinear Dimensionality Reduction** | t-SNE | Reduces dimensionality by preserving local similarities and neighborhood probabilities. | KL-divergence minimization | Useful for visualizing clusters; unsuitable for interpreting global distances or measuring transition costs. |
| **Diffusion-Based Representation** | Diffusion Maps | Constructs a representation using diffusion processes over a similarity graph, capturing the underlying connectivity and geometry. | \(P=D^{-1}W\) | Useful for discovering nonlinear geometric structures and connectivity between products. |
| **Relational Representation Learning** | Graph Embedding | Compresses relational product networks into lower-dimensional vector representations while preserving selected network properties. | \(f:V\rightarrow\mathbb{R}^k\) | Particularly useful when product relationships are more important than raw product attributes. |
| **Spectral Representation** | Spectral Embedding | Uses eigenvectors of graph Laplacians or similarity matrices to derive low-dimensional representations. | \(L=D-W\) | Captures graph connectivity, clusters, and structural relationships. |
| **Multidimensional Representation** | Tensor Decomposition | Decomposes multidimensional product data into lower-dimensional latent components, potentially preserving multiple relationship types. | \(X\approx\sum_{r=1}^{R}a_r\otimes b_r\otimes c_r\) | Particularly useful for multilayer product spaces involving technological, economic, and productive relationships. |
| **Topological Analysis** | Persistent Homology | Identifies topological features that persist across different scales of a product-space representation. | Persistence diagrams \(D_k\) | Useful for evaluating connectivity, clusters, loops, and higher-order topological structures; not itself a dimensionality-reduction method. |
| **Generative Modeling** | Generative Grammars | Represents product configurations through a finite set of production rules that recursively generate valid configurations. | \(S\rightarrow f(S_1,S_2,\ldots,S_n)\) | Highly interpretable; useful for representing product architectures and technical composition. |
| **Generative Modeling** | Combinatorial Generators | Generates products through combinations of elements drawn from a defined universe of technical elements. | \(\mathcal P=G(T)=\{S\subseteq T:C(S)=1\}\) | Useful for representing the combinatorial space of possible products; can suffer from combinatorial explosion. |
| **Constraint-Based Generation** | Constraint-Based Generation | Generates valid product configurations subject to technical, functional, and productive constraints. | \(C(x_1,\ldots,x_n)=1\) | Explicitly represents feasibility; useful for identifying technically possible products. |
| **Parametric Generation** | Parametric Generation | Generates product configurations by varying a limited set of parameters within a predefined generative model. | \(p=G(\theta),\;\theta\in\Theta\) | Compact and interpretable when the generative parameters are meaningful; depends on model specification. |
| **Probabilistic Generative Modeling** | Probabilistic Generative Models | Models the probability distribution of products and generates new configurations according to learned statistical patterns. | \(p\sim P_\theta(p)\) | Captures uncertainty and variation; generated products may not satisfy technical feasibility constraints. |
| **Generative Modeling** | Generative Adversarial Networks (GAN) | Learns to generate product representations through competition between a generator and discriminator. | \(\min_G\max_D V(D,G)\) | Can generate complex configurations; training stability and feasibility are important limitations. |
| **Generative Modeling** | Diffusion Models | Learns to generate product configurations through iterative denoising of initially noisy representations. | \(p_\theta(x_{t-1}\mid x_t)\) | Powerful for complex generation; computationally demanding and potentially difficult to constrain. |
| **Evolutionary Generation** | Evolutionary Generators | Generates new configurations through iterative mutation, recombination, selection, and evaluation. | \(P_{t+1}=\mathcal E(P_t)\) | Useful for exploring possible product configurations and evolutionary pathways. |
| **Generative Structure Discovery** | Grammar Induction | Infers underlying generative rules from an existing collection of products or configurations. | \(\hat G=\arg\min_G[L(G)+L(\mathcal P\mid G)]\) | Particularly interesting for discovering compact generative explanations from observed products. |
| **Generative Structure Discovery** | Program Synthesis | Attempts to discover executable rules or programs that reproduce observed product configurations. | \(\hat G=\arg\min_G L(G)\;\text{s.t.}\;G(T)\approx\mathcal P\) | Can produce explicit generative mechanisms; computationally challenging. |
| **Relational Generation** | Hypergraph Generation | Generates product configurations as combinations of multiple interconnected technical elements. | \(\mathcal H=(V,E),\;E\subseteq 2^V\) | Useful for representing multi-element technical configurations and their relationships. |

### What is the appropriate description of the late nineteenth-century Product Space, its structural nature, and inner `combinatorial generators`  /  `group generator`?

> Or What are the minimal generative elements and combinatorial rules necessary to reconstruct the industrial Product Space of the late nineteenth century?

> **Note:** Some people mistakenly assume that establishing a machinery industry requires the prior domestic existence of steel or even coal industries. These are not necessary prerequisites: materials, energy, intermediate goods, machinery, and other industrial inputs can be acquired through international trade. Japan, Switzerland, Italy, and Denmark provide historical examples of countries that developed significant mechanical engineering and machinery industries despite substantial limitations in domestic coal availability and, in some cases, other raw materials. They accomplished this through imported inputs, machinery, and technologies while progressively developing their domestic engineering, manufacturing, and technical capabilities. The existence of a productive capability should therefore not be confused with domestic self-sufficiency in all its inputs, nor should the industrial dependencies of a particular productive activity automatically be interpreted as requirements for the prior domestic development of the corresponding upstream industries.


How to think about this?
| Structure | What it represents |
|---|---|
| **Generative Element Space** | The fundamental materials, knowledge, processes, equipment, components, skills, and organizational capabilities. |
| **Combinatorial Rule System** | The operations, transformations, integrations, and constraints through which productive configurations are generated. |
| **Productive Configuration Space** | The possible combinations of productive elements and their resulting technical systems and products. |
| **Industrial Dependency Structure** | The relationships through which industries depend on, enable, and supply one another. |
| **Historical Evolution Structure** | The emergence, acquisition, recombination, specialization, and improvement of productive capabilities over time. |

Product Space:

| Industrial system | Foundational productive elements | Industries and products enabled |
|---|---|---|
| Coal and steam | Coal, boilers, steam engines, metallurgy | Mining machinery, locomotives, steamships, industrial machinery. |
| Iron and steel | Iron ore, coke, furnaces, metallurgical knowledge | Rails, structural steel, machinery, tools, industrial equipment. |
| Mechanical engineering | Machine tools, precision engineering, skilled metalworking | Engines, textile machinery, agricultural machinery, industrial equipment. |
| Chemical industry | Chemical knowledge, industrial reactors, feedstocks | Dyes, fertilizers, acids, industrial chemicals, pharmaceuticals. |
| Electrical engineering | Electromagnetism, copper, generators, insulation | Electric motors, generators, lighting, electrical equipment. |
| Textile industry | Fibres, spinning machinery, weaving machinery, mechanical power | Cotton textiles, wool textiles, synthetic and artificial fibres. |
| Transport and communications | Steel, mechanical engineering, energy, electrical systems | Railways, ships, telegraph equipment, transport machinery. |

Generators:

> Coal -> Iron -> Steel -> Mechanism Indutry.

| Generative capability | Direct productive applications | Broader generative significance |
|---|---|---|
| Metallurgy | Iron, steel, metal components. | Enables machinery, railway equipment, engines, tools, and industrial infrastructure. |
| Machine-tool manufacturing | Lathes, milling machines, drilling machines. | Enables the production and improvement of other machines. |
| Chemical engineering | Acids, dyes, fertilizers, industrial chemicals. | Enables multiple chemical industries and improves processes in other industries. |
| Electrical engineering | Generators, motors, electrical equipment. | Enables electrification and new industrial production configurations. |
| Precision engineering | Instruments, bearings, measuring devices. | Enables more demanding mechanical systems and higher manufacturing accuracy. |
| Industrial energy systems | Steam engines, turbines, generators. | Expands the scale and technical possibilities of industrial production. |

### What does it take to enter a given productive activity set, and what is gained by doing so?

| Aspect | Technical question | Description |
|---|---|---|
| **Reachability** | What productive activities become reachable? | Identifies the productive activities that can potentially be developed following the transition. |
| **Requirements** | What conditions are necessary to undertake the transition? | Identifies the required capabilities, resources, technologies, knowledge, infrastructure, and institutional conditions. |
| **Transformation Cost** | What resources and sacrifices are necessary to accomplish the transition? | Evaluates financial, material, technical, organizational, and temporal costs. |
| **Direct Gains** | What immediate benefits result from the transition? | Identifies direct economic, productive, technological, and organizational gains. |
| **Capability Effects** | What capabilities are acquired, strengthened, transformed, or lost? | Examines changes in the productive capabilities of the economic system. |
| **Reachability Effects** | How does the transition change the set of subsequently reachable activities? | Evaluates the expansion, contraction, or reconfiguration of future productive possibilities. |
| **Competitive Effects** | How does the transition affect productive competitiveness? | Examines changes in productivity, production costs, quality, technological differentiation, and market access. |
| **Structural Effects** | How does the transition affect the composition and configuration of the production space? | Examines changes in productive specialization, interdependencies, integration, and industrial structure. |
| **Dependencies** | What new dependencies does the transition create or intensify? | Identifies dependencies on foreign technologies, imported inputs, suppliers, infrastructure, and external markets. |
| **Risks and Uncertainties** | What potential adverse outcomes and uncertainties accompany the transition? | Examines technological, economic, operational, and market uncertainties. |
| **Reversibility** | To what extent can the transition be reversed, modified, or redirected? | Evaluates the permanence of investments, technological commitments, and structural changes. |
| **Time Horizon** | How do the transition's costs, gains, and consequences evolve over time? | Distinguishes immediate, intermediate, and long-term effects. |

## References

- Hidalgo, César A., Klinger, Bailey, Barabási, Albert-László & Hausmann, Ricardo (2007). "The Product Space Conditions the Development of Nations". *Science* 317 (5837): 482–487.
- Hausmann, Ricardo & Klinger, Bailey (2006). "Structural Transformation and Patterns of Comparative Advantage in the Product Space". CID Working Paper 128, Harvard University.
- Hidalgo, César A. & Hausmann, Ricardo (2009). "The Building Blocks of Economic Complexity". *PNAS* 106 (26): 10570–10575.
- Hausmann, Ricardo & Hidalgo, César A. (2011). "The Network Structure of Economic Output". *Journal of Economic Growth* 16 (4): 309–342.
- Hausmann, Ricardo, Hidalgo, César A., Bustos, Sebastián, Coscia, Michele, Simoes, Alexander & Yildirim, Muhammed A. (2014). *The Atlas of Economic Complexity: Mapping Paths to Prosperity*. Cambridge, MA: MIT Press.
- Tacchella, Andrea, Cristelli, Matthieu, Caldarelli, Guido, Gabrielli, Andrea & Pietronero, Luciano (2012). "A New Metrics for Countries' Fitness and Products' Complexity". *Scientific Reports* 2: 723.
- Hidalgo, César A. (2021). "Economic Complexity Theory and Applications". *Nature Reviews Physics* 3: 92–113.
- Balassa, Béla (1965). "Trade Liberalisation and 'Revealed' Comparative Advantage". *The Manchester School* 33 (2): 99–123.
- [The Atlas of Economic Complexity — Harvard Growth Lab](https://atlas.cid.harvard.edu/)
- [Economic Complexity](/view.html?p=notes/epistemica/complexity/economic-complexity.md) · [Economic Diversification](/view.html?p=notes/social/collective/governance/domain/production/diversification/economic-diversification.md) · [Productive Policy](/view.html?p=notes/social/collective/governance/domain/production/productive-policy.md) · [EU Smart Specialisation Strategy](/view.html?p=notes/social/collective/governance/writing/case/eu-smart-specialisation-strategy.md) — the corpus contexts.

- [Generating set of a group](https://en.wikipedia.org/wiki/Generating_set_of_a_group)
