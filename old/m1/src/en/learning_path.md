# Learning Path and Progress Checklist

Times assume about 200 words of English prose per minute, rounded up. Allow extra time for diagrams, derivations and exercises. Print the checklist or copy it into your notes. This page does not save progress. If you get stuck, revisit the prerequisites and try the checkpoint again.

## Four entry modes

All six paths can be read independently. To get started, pick one of four entry modes:

- **Kernel-first**: start with the [World Kernel and Thinking Map](world_logic.md) — five cross-domain invariants plus one verification loop — put the spine of the whole book in your head, then choose a path.
- **Map-first**: look at the chapter tables on this page and the [Mental Models](mental_models.md) page first, see how six paths and models fit together, then start at chapter 1 of any path.
- **Problem-first**: start from a real question you are curious about right now, and follow it to the chapter and path that answers it.
- **Linear**: read one path from chapter 1 to its last chapter in order, then move to the next path.

## Four levels of progress

Understanding the world is walked in four levels: **了解世界 (Know the world)** — a trustworthy overview and vocabulary → **认知世界 (Make sense of the world)** — models, evidence, and causal reasoning → **理解世界 (Understand the world)** — cross-path synthesis and value judgment → **独立判断与行动 (Independent judgment and action)** — predict first, verify, practice, revise on feedback. No single path and no AI answer can walk these levels for you; each level has pages and checkpoints you can use.

## Nine support pages

The book has nine support pages:

1. [Introduction](introduction.md)
2. Learning Path and Progress Checklist (this page)
3. [World Kernel and Thinking Map](world_logic.md)
4. [Independent Capability](independent_capability.md)
5. [Mental Models](mental_models.md)
6. [Universal Values](values.md)
7. [About Hello](about-hello.md)
8. [FAQ](faq.md)
9. [Glossary](glossary.md)

Pages 3 and 4 belong to the kernel layer; you can jump into them at any time, but they are not prerequisites for reading any path.

## Mastery criteria and remediation

After each chapter, ask three questions: can you explain the core idea in your own words without notes; can you walk through the key derivation or argument; can you give a new example not in the book. For each core concept, also use the three retrieval hooks: ① what is its simplest case? ② which fundamental invariant or model does it instantiate? ③ where else does the same structure appear in another context? If not, return along the prerequisite chain, reread, and retry the self-check.

## Printable progress checklist

- [ ] Finish an initial read of all six paths
- [ ] Complete at least one stage review per path
- [ ] Use the prerequisite chain to remediate any stuck point
- [ ] State all three retrieval hooks for each core concept: simplest case, fundamental invariant/model, another context


## Math

| Chapter | Title | Difficulty | Reading time | Prerequisites | Checkpoint |
|---|---|---|---|---|---|
| [01](math/01-probability-intuition.md) | Probability: From Intuition to Counting | foundational | 11 min | None | Explain the gambler's fallacy |
| [02](math/02-statistics-judgment.md) | Statistics: From Averages to Judgment | foundational | 11 min | [01-probability-intuition.md](math/01-probability-intuition.md) | Interpret spread；Spot a base-rate error |
| [03](math/03-exponential-growth.md) | Exponential Growth: Why Intuition Underestimates Change | intermediate | 10 min | [02-statistics-judgment.md](math/02-statistics-judgment.md) | Compare linear and exponential growth |
| [04](math/04-logarithms.md) | Logarithms: Turning Multiplication into Addition | intermediate | 13 min | [03-exponential-growth.md](math/03-exponential-growth.md) | Invert an exponential with a logarithm |
| [05](math/05-similar-triangles.md) | Similarity: Measuring a Tower from Its Shadow | intermediate | 17 min | [04-logarithms.md](math/04-logarithms.md) | Measure heights with similar triangles |
| [06](math/06-pythagorean-theorem.md) | The Pythagorean Theorem: Starting from the Diagonal | intermediate | 16 min | [05-similar-triangles.md](math/05-similar-triangles.md) | Use the Pythagorean theorem to compute distance |
| [07](math/07-circles.md) | Circles: Why Wheels Are Round | intermediate | 20 min | [06-pythagorean-theorem.md](math/06-pythagorean-theorem.md) | Explain circle relationships |
| [08](math/08-rotation-projection.md) | Rotation and Projection: Seeing the World by Turning It | intermediate | 17 min | [07-circles.md](math/07-circles.md) | Identify rotations and orthographic views |
| [09](math/09-logic-argumentation.md) | Logic and Argument: Making Conclusions Hold Up to Questions | intermediate | 11 min | [08-rotation-projection.md](math/08-rotation-projection.md) | Evaluate an argument；Build a counterexample |
| [10](math/10-quadratic-families.md) | Quadratics: Three Faces of Squared Relationships | intermediate | 17 min | [09-logic-argumentation.md](math/09-logic-argumentation.md) | Solve and model quadratic relationships |
| [11](math/11-functions-modeling.md) | Functions and Modeling: Putting Reality into Relationships | intermediate | 14 min | [10-quadratic-families.md](math/10-quadratic-families.md) | State the domain and assumptions |
| [12](math/12-calculus-rates.md) | Calculus (Part 1): What Is a Rate of Change? | advanced | 11 min | [11-functions-modeling.md](math/11-functions-modeling.md) | Explain the derivative |
| [13](math/13-calculus-accumulation.md) | Calculus (Part 2): Accumulation and Area | advanced | 12 min | [12-calculus-rates.md](math/12-calculus-rates.md) | Connect rate of change and accumulation |
| [14](math/14-comprehensive-self-check.md) | Math Path Comprehensive Self-Check: Seeing the World Anew | advanced | 12 min | [13-calculus-accumulation.md](math/13-calculus-accumulation.md) | Math path comprehensive mastery |

Solid arrows lead from a prerequisite to what builds on it. Dotted arrows point to related ideas you can revisit.

Track three calculus results separately. Can you read a tangent slope with units? If you confuse two slopes, revisit the [cycling graph](math/12-calculus-rates.md). Can you compute a net change and use the initial value to find the final one? If stuck, redraw the [tank strips](math/13-calculus-accumulation.md). Hide the formulas. Rebuild the rate from two readings and the net change from sums over short intervals. If you cannot write the readings, revisit [inputs and outputs](math/11-functions-modeling.md).

```mermaid
flowchart TD
    n_probability_foundations["Probability foundations: understanding uncertainty through frequency"]
    n_explain_gamblers_fallacy["Explain the gambler's fallacy"]
    n_probabilistic_thinking["Probabilistic thinking"]
    n_descriptive_statistics["Descriptive statistics: averages and spread"]
    n_base_rates["Base rates"]
    n_interpret_spread["Interpret spread"]
    n_spot_base_rate_error["Spot a base-rate error"]
    n_exponential_growth["Exponential growth"]
    n_compare_linear_exponential["Compare linear and exponential growth"]
    n_compounding["Compounding and accumulation"]
    n_logarithms["Logarithms: the inverse of exponentials"]
    n_invert_exponential_with_log["Invert an exponential with a logarithm"]
    n_scale_thinking["Scale thinking"]
    n_similar_triangles_proportion["Similar triangles and proportion"]
    n_measure_with_similar_triangles["Measure heights with similar triangles"]
    n_pythagorean_distance["Pythagorean theorem: the side-length relation in right triangles"]
    n_acute_angle_ratios["Acute-angle trigonometric ratios: the angle decides the side ratio"]
    n_use_pythagorean_theorem["Use the Pythagorean theorem to compute distance"]
    n_circles_pi_arc_sector["Circles: pi, arc length, and sector area"]
    n_explain_circle_relationships["Explain circle relationships"]
    n_rotation_projection["Rotation and projection: seeing the world by turning it"]
    n_identify_rotations_and_views["Identify rotations and orthographic views"]
    n_deductive_logic["Deductive logic"]
    n_proof_and_counterexample["Proof and counterexample"]
    n_evaluate_argument["Evaluate an argument"]
    n_build_counterexample["Build a counterexample"]
    n_first_principles["First principles"]
    n_inversion["Inversion"]
    n_quadratic_families["Quadratics: radicals, equations, and parabolas"]
    n_solve_and_model_quadratics["Solve and model quadratic relationships"]
    n_functions_as_models["Functions as models"]
    n_state_domain_assumptions["State the domain and assumptions"]
    n_map_is_not_territory["The map is not the territory"]
    n_inverse_variation["Inverse variation: change where the product stays fixed"]
    n_derivative_rate_of_change["Derivative: instantaneous rate of change"]
    n_explain_derivative["Explain the derivative"]
    n_marginal_thinking["Marginal thinking"]
    n_integral_accumulation["Integral: accumulation and area"]
    n_connect_rate_and_area["Connect rate of change and accumulation"]
    n_math_worldview_synthesis["Math worldview synthesis"]
    n_math_path_mastery["Math path comprehensive mastery"]
    n_probability_foundations --> n_descriptive_statistics
    n_probability_foundations -.-> n_base_rates
    n_descriptive_statistics -.-> n_base_rates
    n_descriptive_statistics --> n_exponential_growth
    n_exponential_growth --> n_logarithms
    n_deductive_logic -.-> n_proof_and_counterexample
    n_functions_as_models --> n_derivative_rate_of_change
    n_derivative_rate_of_change --> n_integral_accumulation
    n_integral_accumulation --> n_math_worldview_synthesis
    n_probability_foundations -.-> n_probabilistic_thinking
    n_descriptive_statistics -.-> n_probabilistic_thinking
    n_exponential_growth -.-> n_compounding
    n_logarithms -.-> n_scale_thinking
    n_deductive_logic -.-> n_first_principles
    n_proof_and_counterexample -.-> n_inversion
    n_functions_as_models -.-> n_map_is_not_territory
    n_derivative_rate_of_change -.-> n_marginal_thinking
    n_integral_accumulation -.-> n_compounding
    n_probability_foundations -.-> n_explain_gamblers_fallacy
    n_descriptive_statistics -.-> n_interpret_spread
    n_base_rates -.-> n_spot_base_rate_error
    n_exponential_growth -.-> n_compare_linear_exponential
    n_logarithms -.-> n_invert_exponential_with_log
    n_deductive_logic -.-> n_evaluate_argument
    n_proof_and_counterexample -.-> n_build_counterexample
    n_functions_as_models -.-> n_state_domain_assumptions
    n_derivative_rate_of_change -.-> n_explain_derivative
    n_integral_accumulation -.-> n_connect_rate_and_area
    n_math_worldview_synthesis -.-> n_math_path_mastery
    n_logarithms --> n_similar_triangles_proportion
    n_similar_triangles_proportion --> n_pythagorean_distance
    n_pythagorean_distance --> n_circles_pi_arc_sector
    n_circles_pi_arc_sector --> n_rotation_projection
    n_rotation_projection --> n_deductive_logic
    n_proof_and_counterexample --> n_quadratic_families
    n_quadratic_families --> n_functions_as_models
    n_similar_triangles_proportion -.-> n_measure_with_similar_triangles
    n_similar_triangles_proportion -.-> n_scale_thinking
    n_similar_triangles_proportion -.-> n_first_principles
    n_pythagorean_distance -.-> n_use_pythagorean_theorem
    n_pythagorean_distance -.-> n_first_principles
    n_circles_pi_arc_sector -.-> n_explain_circle_relationships
    n_circles_pi_arc_sector -.-> n_compounding
    n_circles_pi_arc_sector -.-> n_integral_accumulation
    n_rotation_projection -.-> n_identify_rotations_and_views
    n_rotation_projection -.-> n_inversion
    n_quadratic_families -.-> n_solve_and_model_quadratics
    n_quadratic_families -.-> n_compounding
    n_functions_as_models -.-> n_inverse_variation
```

### Stage review and remediation

Chapter 5 contains the stage review. Chapter 8 (14 for math) is the path-end comprehensive review. Stage checkpoint: close the book and run the three retrieval hooks (simplest case / fundamental invariant or model / another context) over the first five chapters’ core concepts. If a checkpoint fails, return to the prerequisite chapter first, then retry the stage review or comprehensive self-check. Follow the prerequisite chain in order.

### Progress checklist

- [ ] 01 Probability: From Intuition to Counting
- [ ] 02 Statistics: From Averages to Judgment
- [ ] 03 Exponential Growth: Why Intuition Underestimates Change
- [ ] 04 Logarithms: Turning Multiplication into Addition
- [ ] 05 Similarity: Measuring a Tower from Its Shadow
- [ ] 06 The Pythagorean Theorem: Starting from the Diagonal
- [ ] 07 Circles: Why Wheels Are Round
- [ ] 08 Rotation and Projection: Seeing the World by Turning It
- [ ] 09 Logic and Argument: Making Conclusions Hold Up to Questions
- [ ] 10 Quadratics: Three Faces of Squared Relationships
- [ ] 11 Functions and Modeling: Putting Reality into Relationships
- [ ] 12 Calculus (Part 1): What Is a Rate of Change?
- [ ] 13 Calculus (Part 2): Accumulation and Area
- [ ] 14 Math Path Comprehensive Self-Check: Seeing the World Anew
- [ ] Complete the path practice project: Math ([full brief](independent_capability.md#path-practice-project-brief-math))

## Philosophy

| Chapter | Title | Difficulty | Reading time | Prerequisites | Checkpoint |
|---|---|---|---|---|---|
| [01](philosophy/01-thinking-frameworks.md) | Thinking Frameworks: Build the Frame First | foundational | 8 min | None | Decompose a Problem with First Principles |
| [02](philosophy/02-seek-truth-from-facts.md) | Seek Truth from Facts: Start from Evidence | foundational | 9 min | [01-thinking-frameworks.md](philosophy/01-thinking-frameworks.md) | Identify Testable Claims |
| [03](philosophy/03-cognitive-biases.md) | Cognitive Biases: When Shortcuts Fail | intermediate | 7 min | [02-seek-truth-from-facts.md](philosophy/02-seek-truth-from-facts.md) | Identify Anchoring and Availability Biases |
| [04](philosophy/04-mindware.md) | Mindware: Tools Installed in Your Brain | intermediate | 7 min | [03-cognitive-biases.md](philosophy/03-cognitive-biases.md) | Distinguish Declarative from Procedural Knowledge |
| [05](philosophy/05-stoicism-control.md) | Stoicism: Sorting the Controllable from the Uncontrollable | intermediate | 10 min | [04-mindware.md](philosophy/04-mindware.md) | Apply the Dichotomy of Control |
| [06](philosophy/06-multi-perspective-thinking.md) | Multi-Perspective Thinking: Holding Several Views at Once | advanced | 10 min | [05-stoicism-control.md](philosophy/05-stoicism-control.md) | Steelman an Opposing View |
| [07](philosophy/07-scientific-method-evidence.md) | Scientific Method, Logic, and Evidence | advanced | 8 min | [06-multi-perspective-thinking.md](philosophy/06-multi-perspective-thinking.md) | Evaluate a Research Claim |
| [08](philosophy/08-comprehensive-review.md) | Philosophy Comprehensive Review: Basics, Ethics, and Epistemology | advanced | 9 min | [07-scientific-method-evidence.md](philosophy/07-scientific-method-evidence.md) | Philosophy Path Mastery |

```mermaid
flowchart TD
    n_framework_thinking["Framework Thinking: Build the Frame First"]
    n_decompose_problem["Decompose a Problem with First Principles"]
    n_first_principles["First Principles"]
    n_map_is_not_territory["The Map Is Not the Territory"]
    n_fact_vs_opinion["Facts vs Opinions: Distinguishing Testable Statements"]
    n_identify_testable_claims["Identify Testable Claims"]
    n_probabilistic_thinking["Probabilistic Thinking"]
    n_cognitive_biases["Cognitive Biases: When Shortcuts Fail"]
    n_identify_anchoring_availability["Identify Anchoring and Availability Biases"]
    n_inversion["Inversion"]
    n_mindware["Mindware: Tools Installed in the Brain"]
    n_distinguish_declarative_procedural["Distinguish Declarative from Procedural Knowledge"]
    n_compounding["Compounding"]
    n_stoic_dichotomy_control["Stoic Dichotomy of Control"]
    n_apply_control_dichotomy["Apply the Dichotomy of Control"]
    n_multi_perspective_thinking["Multi-Perspective Thinking"]
    n_steelman_opposing_view["Steelman an Opposing View"]
    n_scientific_method["Scientific Method and Evidence"]
    n_evaluate_research_claim["Evaluate a Research Claim"]
    n_philosophy_synthesis["Philosophy Synthesis: Infrastructure of Thinking"]
    n_philosophy_path_mastery["Philosophy Path Mastery"]
    n_framework_thinking --> n_fact_vs_opinion
    n_fact_vs_opinion --> n_cognitive_biases
    n_cognitive_biases --> n_mindware
    n_mindware --> n_stoic_dichotomy_control
    n_stoic_dichotomy_control --> n_multi_perspective_thinking
    n_multi_perspective_thinking --> n_scientific_method
    n_scientific_method --> n_philosophy_synthesis
    n_framework_thinking -.-> n_decompose_problem
    n_framework_thinking -.-> n_first_principles
    n_framework_thinking -.-> n_map_is_not_territory
    n_fact_vs_opinion -.-> n_identify_testable_claims
    n_fact_vs_opinion -.-> n_probabilistic_thinking
    n_cognitive_biases -.-> n_identify_anchoring_availability
    n_cognitive_biases -.-> n_inversion
    n_mindware -.-> n_distinguish_declarative_procedural
    n_mindware -.-> n_compounding
    n_stoic_dichotomy_control -.-> n_apply_control_dichotomy
    n_multi_perspective_thinking -.-> n_steelman_opposing_view
    n_scientific_method -.-> n_evaluate_research_claim
    n_philosophy_synthesis -.-> n_philosophy_path_mastery
```

### Stage review and remediation

Chapter 5 contains the stage review. Chapter 8 (14 for math) is the path-end comprehensive review. Stage checkpoint: close the book and run the three retrieval hooks (simplest case / fundamental invariant or model / another context) over the first five chapters’ core concepts. If a checkpoint fails, return to the prerequisite chapter first, then retry the stage review or comprehensive self-check. Follow the prerequisite chain in order.

### Progress checklist

- [ ] 01 Thinking Frameworks: Build the Frame First
- [ ] 02 Seek Truth from Facts: Start from Evidence
- [ ] 03 Cognitive Biases: When Shortcuts Fail
- [ ] 04 Mindware: Tools Installed in Your Brain
- [ ] 05 Stoicism: Sorting the Controllable from the Uncontrollable
- [ ] 06 Multi-Perspective Thinking: Holding Several Views at Once
- [ ] 07 Scientific Method, Logic, and Evidence
- [ ] 08 Philosophy Comprehensive Review: Basics, Ethics, and Epistemology
- [ ] Complete the path practice project: Philosophy ([full brief](independent_capability.md#path-practice-project-brief-philosophy))

## Society

| Chapter | Title | Difficulty | Reading time | Prerequisites | Checkpoint |
|---|---|---|---|---|---|
| [01](society/01-money-from-where.md) | Where Money Comes From: From Barter to Credit | foundational | 8 min | None | Explain money as credit |
| [02](society/02-debt-and-promises.md) | Debt: Borrowing from the Future | foundational | 8 min | [01-money-from-where.md](society/01-money-from-where.md) | Explain interest as time's price |
| [03](society/03-financial-cycles.md) | Financial Cycles: Why Booms Turn to Busts | intermediate | 9 min | [02-debt-and-promises.md](society/02-debt-and-promises.md) | Explain cycle turning points |
| [04](society/04-double-entry-bookkeeping.md) | Double-Entry Bookkeeping: What Can Balanced Books Miss? | intermediate | 7 min | [03-financial-cycles.md](society/03-financial-cycles.md) | Explain the accounting equation |
| [05](society/05-information-diffusion-history.md) | A History of Information Diffusion: From Word of Mouth to Networks | intermediate | 8 min | [04-double-entry-bookkeeping.md](society/04-double-entry-bookkeeping.md) | Explain media shifts |
| [06](society/06-information-literacy.md) | Information Literacy: Judging in the Noise | advanced | 7 min | [05-information-diffusion-history.md](society/05-information-diffusion-history.md) | Evaluate information credibility |
| [07](society/07-institutions-and-cooperation.md) | Institutions and Cooperation: How Societies Solve Problems | advanced | 8 min | [06-information-literacy.md](society/06-information-literacy.md) | Explain institutional design |
| [08](society/08-comprehensive-review.md) | Society Comprehensive Review: From Exchange to Institutions | advanced | 8 min | [07-institutions-and-cooperation.md](society/07-institutions-and-cooperation.md) | Society path comprehensive mastery |

```mermaid
flowchart TD
    n_money_origin["Money origin: from barter to credit"]
    n_transaction_costs["Transaction costs and medium of exchange"]
    n_explain_money_as_credit["Explain money as credit"]
    n_map_is_not_territory["Map is not territory"]
    n_debt_and_interest["Debt and interest: the price of time"]
    n_promise_and_default["Promise and default: foundation of the credit system"]
    n_explain_interest_as_time_price["Explain interest as time's price"]
    n_compounding["Compounding and accumulation"]
    n_credit_cycles["Credit cycles: boom and contraction"]
    n_leverage_and_bubbles["Leverage and bubbles"]
    n_explain_cycle_turning_point["Explain cycle turning points"]
    n_inversion["Inversion"]
    n_double_entry_bookkeeping["Double-entry bookkeeping: equal debit and credit totals"]
    n_accounting_equation["Accounting equation: assets = liabilities + equity"]
    n_explain_accounting_equation["Explain the accounting equation"]
    n_first_principles["First principles"]
    n_information_diffusion["Information diffusion: from oral to algorithmic"]
    n_media_evolution["Media evolution and filtering mechanisms"]
    n_explain_media_shift["Explain media shifts"]
    n_scale_thinking["Scale thinking"]
    n_information_literacy["Information literacy: source verification and cross-verification"]
    n_source_verification["Source verification and base rate judgment"]
    n_evaluate_information_credibility["Evaluate information credibility"]
    n_probabilistic_thinking["Probabilistic thinking"]
    n_institutions["Institutions: solving collective action problems"]
    n_cooperation_and_trust["Cooperation and trust: public goods and games"]
    n_explain_institution_design["Explain institutional design"]
    n_society_synthesis["Society system synthesis: from exchange to institutions"]
    n_society_path_mastery["Society path comprehensive mastery"]
    n_money_origin -.-> n_transaction_costs
    n_transaction_costs --> n_debt_and_interest
    n_debt_and_interest -.-> n_promise_and_default
    n_debt_and_interest --> n_credit_cycles
    n_credit_cycles -.-> n_leverage_and_bubbles
    n_credit_cycles --> n_double_entry_bookkeeping
    n_double_entry_bookkeeping -.-> n_accounting_equation
    n_double_entry_bookkeeping --> n_information_diffusion
    n_information_diffusion -.-> n_media_evolution
    n_information_diffusion --> n_information_literacy
    n_information_literacy -.-> n_source_verification
    n_information_literacy --> n_institutions
    n_institutions -.-> n_cooperation_and_trust
    n_institutions --> n_society_synthesis
    n_money_origin -.-> n_explain_money_as_credit
    n_debt_and_interest -.-> n_explain_interest_as_time_price
    n_credit_cycles -.-> n_explain_cycle_turning_point
    n_double_entry_bookkeeping -.-> n_explain_accounting_equation
    n_information_diffusion -.-> n_explain_media_shift
    n_information_literacy -.-> n_evaluate_information_credibility
    n_institutions -.-> n_explain_institution_design
    n_society_synthesis -.-> n_society_path_mastery
    n_money_origin -.-> n_map_is_not_territory
    n_debt_and_interest -.-> n_compounding
    n_credit_cycles -.-> n_inversion
    n_double_entry_bookkeeping -.-> n_first_principles
    n_information_diffusion -.-> n_scale_thinking
    n_information_literacy -.-> n_probabilistic_thinking
    n_institutions -.-> n_first_principles
    n_society_synthesis -.-> n_map_is_not_territory
```

### Stage review and remediation

Chapter 5 contains the stage review. Chapter 8 (14 for math) is the path-end comprehensive review. Stage checkpoint: close the book and run the three retrieval hooks (simplest case / fundamental invariant or model / another context) over the first five chapters’ core concepts. If a checkpoint fails, return to the prerequisite chapter first, then retry the stage review or comprehensive self-check. Follow the prerequisite chain in order.

### Progress checklist

- [ ] 01 Where Money Comes From: From Barter to Credit
- [ ] 02 Debt: Borrowing from the Future
- [ ] 03 Financial Cycles: Why Booms Turn to Busts
- [ ] 04 Double-Entry Bookkeeping: What Can Balanced Books Miss?
- [ ] 05 A History of Information Diffusion: From Word of Mouth to Networks
- [ ] 06 Information Literacy: Judging in the Noise
- [ ] 07 Institutions and Cooperation: How Societies Solve Problems
- [ ] 08 Society Comprehensive Review: From Exchange to Institutions
- [ ] Complete the path practice project: Society ([full brief](independent_capability.md#path-practice-project-brief-society))

## Life

| Chapter | Title | Difficulty | Reading time | Prerequisites | Checkpoint |
|---|---|---|---|---|---|
| [01](life/01-abz-planning.md) | ABZ Planning: Preparing Three Plans for Uncertainty | foundational | 8 min | None | Design ABZ plan |
| [02](life/02-iceberg-model.md) | The Iceberg Model: Seeing Below the Surface | foundational | 9 min | [01-abz-planning.md](life/01-abz-planning.md) | Identify hidden structure |
| [03](life/03-cognitive-breakthrough.md) | Cognitive Breakthrough: Breaking Invisible Boundaries | intermediate | 7 min | [02-iceberg-model.md](life/02-iceberg-model.md) | Identify cognitive boundary |
| [04](life/04-after-action-review.md) | After-Action Review: Extracting Knowledge from Experience | intermediate | 9 min | [03-cognitive-breakthrough.md](life/03-cognitive-breakthrough.md) | Conduct after-action review |
| [05](life/05-leadership.md) | Leadership: Influencing Others and Taking Responsibility | intermediate | 9 min | [04-after-action-review.md](life/04-after-action-review.md) | Explain leadership without authority |
| [06](life/06-knowledge-types-and-gaps.md) | Knowledge Types and Gaps: Knowing What You Know | advanced | 9 min | [05-leadership.md](life/05-leadership.md) | Distinguish explicit and tacit knowledge |
| [07](life/07-happiness-relationships-meaning.md) | Happiness, Relationships, and Meaning: Three Supports of Life | advanced | 9 min | [06-knowledge-types-and-gaps.md](life/06-knowledge-types-and-gaps.md) | Evaluate life balance |
| [08](life/08-comprehensive-review.md) | Life Comprehensive Review: Putting Choices Back into Time | advanced | 10 min | [07-happiness-relationships-meaning.md](life/07-happiness-relationships-meaning.md) | Integrate Life path concepts |

```mermaid
flowchart TD
    n_abz_planning["ABZ planning"]
    n_iceberg_model["Iceberg model"]
    n_cognitive_boundary["Cognitive boundary"]
    n_after_action_review["After-action review"]
    n_leadership_responsibility["Leadership and responsibility"]
    n_knowledge_types_and_gaps["Knowledge types and gaps"]
    n_happiness_relationships_meaning["Happiness, relationships, and meaning"]
    n_comprehensive_life_review["Comprehensive life review"]
    n_probabilistic_thinking["Probabilistic thinking"]
    n_inversion["Inversion"]
    n_map_is_not_territory["Map is not territory"]
    n_first_principles["First principles"]
    n_compounding["Compounding"]
    n_marginal_thinking["Marginal thinking"]
    n_design_abz_plan["Design ABZ plan"]
    n_identify_hidden_structure["Identify hidden structure"]
    n_identify_cognitive_boundary["Identify cognitive boundary"]
    n_conduct_after_action_review["Conduct after-action review"]
    n_explain_leadership_without_authority["Explain leadership without authority"]
    n_distinguish_explicit_tacit_knowledge["Distinguish explicit and tacit knowledge"]
    n_evaluate_life_balance["Evaluate life balance"]
    n_integrate_life_path_concepts["Integrate Life path concepts"]
    n_abz_planning --> n_iceberg_model
    n_iceberg_model --> n_cognitive_boundary
    n_cognitive_boundary --> n_after_action_review
    n_after_action_review --> n_leadership_responsibility
    n_leadership_responsibility --> n_knowledge_types_and_gaps
    n_knowledge_types_and_gaps --> n_happiness_relationships_meaning
    n_happiness_relationships_meaning --> n_comprehensive_life_review
    n_probabilistic_thinking -.-> n_abz_planning
    n_inversion -.-> n_cognitive_boundary
    n_map_is_not_territory -.-> n_iceberg_model
    n_first_principles -.-> n_cognitive_boundary
    n_compounding -.-> n_after_action_review
    n_marginal_thinking -.-> n_happiness_relationships_meaning
```

### Stage review and remediation

Chapter 5 contains the stage review. Chapter 8 (14 for math) is the path-end comprehensive review. Stage checkpoint: close the book and run the three retrieval hooks (simplest case / fundamental invariant or model / another context) over the first five chapters’ core concepts. If a checkpoint fails, return to the prerequisite chapter first, then retry the stage review or comprehensive self-check. Follow the prerequisite chain in order.

### Progress checklist

- [ ] 01 ABZ Planning: Preparing Three Plans for Uncertainty
- [ ] 02 The Iceberg Model: Seeing Below the Surface
- [ ] 03 Cognitive Breakthrough: Breaking Invisible Boundaries
- [ ] 04 After-Action Review: Extracting Knowledge from Experience
- [ ] 05 Leadership: Influencing Others and Taking Responsibility
- [ ] 06 Knowledge Types and Gaps: Knowing What You Know
- [ ] 07 Happiness, Relationships, and Meaning: Three Supports of Life
- [ ] 08 Life Comprehensive Review: Putting Choices Back into Time
- [ ] Complete the path practice project: Life ([full brief](independent_capability.md#path-practice-project-brief-life))

## Practice

| Chapter | Title | Difficulty | Reading time | Prerequisites | Checkpoint |
|---|---|---|---|---|---|
| [01](common-sense/01-balanced-life.md) | Balanced Life: Energy, Rhythm, and Tradeoffs | foundational | 8 min | None | Explain energy management vs. time management |
| [02](common-sense/02-second-brain.md) | The Second Brain: Giving Memory to a System | foundational | 10 min | [01-balanced-life.md](common-sense/01-balanced-life.md) | Design a capture system |
| [03](common-sense/03-writing-to-think.md) | Writing to Think: Making Ideas Clear | intermediate | 8 min | [02-second-brain.md](common-sense/02-second-brain.md) | Restructure a paragraph |
| [04](common-sense/04-collaboration.md) | Group Collaboration: Making Work Trackable | intermediate | 9 min | [03-writing-to-think.md](common-sense/03-writing-to-think.md) | Design a handoff protocol |
| [05](common-sense/05-authenticity.md) | Authenticity: Being Yourself and Being Trustworthy | intermediate | 10 min | [04-collaboration.md](common-sense/04-collaboration.md) | Identify authenticity tension |
| [06](common-sense/06-tools-and-attention.md) | Information and Tools: Not Being Led by Your Tools | advanced | 8 min | [05-authenticity.md](common-sense/05-authenticity.md) | Audit your attention |
| [07](common-sense/07-life-systems.md) | Life Systems: Habits, Environment, and Choices | advanced | 8 min | [06-tools-and-attention.md](common-sense/06-tools-and-attention.md) | Design a habit environment |
| [08](common-sense/08-comprehensive-review.md) | Practice Comprehensive Review: Putting Methods Back into Daily Life | advanced | 10 min | [07-life-systems.md](common-sense/07-life-systems.md) | Design a personal daily system |

```mermaid
flowchart TD
    n_energy_management["Energy Management"]
    n_marginal_thinking["Marginal Thinking"]
    n_explain_energy_vs_time["Explain energy management vs. time management"]
    n_external_memory["External Memory System"]
    n_compounding["Compounding"]
    n_design_a_capture_system["Design a capture system"]
    n_writing_as_thinking["Writing as Thinking"]
    n_first_principles["First Principles"]
    n_restructure_a_paragraph["Restructure a paragraph"]
    n_collaboration_interfaces["Collaboration Interfaces"]
    n_map_is_not_territory["Map Is Not Territory"]
    n_design_a_handoff_protocol["Design a handoff protocol"]
    n_authenticity_consistency["Authenticity and Consistency"]
    n_inversion["Inversion"]
    n_identify_authenticity_tension["Identify authenticity tension"]
    n_attention_economics["Attention Economics"]
    n_audit_your_attention["Audit your attention"]
    n_habit_loops["Habit Loops"]
    n_design_a_habit_environment["Design a habit environment"]
    n_life_system_integration["Life System Integration"]
    n_design_a_personal_daily_system["Design a personal daily system"]
    n_energy_management --> n_external_memory
    n_external_memory --> n_writing_as_thinking
    n_writing_as_thinking --> n_collaboration_interfaces
    n_collaboration_interfaces --> n_authenticity_consistency
    n_authenticity_consistency --> n_attention_economics
    n_attention_economics --> n_habit_loops
    n_habit_loops --> n_life_system_integration
    n_marginal_thinking -.-> n_energy_management
    n_map_is_not_territory -.-> n_energy_management
    n_map_is_not_territory -.-> n_external_memory
    n_compounding -.-> n_external_memory
    n_first_principles -.-> n_writing_as_thinking
    n_inversion -.-> n_writing_as_thinking
    n_first_principles -.-> n_collaboration_interfaces
    n_map_is_not_territory -.-> n_collaboration_interfaces
    n_inversion -.-> n_authenticity_consistency
    n_map_is_not_territory -.-> n_authenticity_consistency
    n_marginal_thinking -.-> n_attention_economics
    n_inversion -.-> n_attention_economics
    n_compounding -.-> n_habit_loops
    n_first_principles -.-> n_habit_loops
    n_marginal_thinking -.-> n_life_system_integration
    n_map_is_not_territory -.-> n_life_system_integration
    n_compounding -.-> n_life_system_integration
    n_explain_energy_vs_time -.-> n_energy_management
    n_design_a_capture_system -.-> n_external_memory
    n_restructure_a_paragraph -.-> n_writing_as_thinking
    n_design_a_handoff_protocol -.-> n_collaboration_interfaces
    n_identify_authenticity_tension -.-> n_authenticity_consistency
    n_audit_your_attention -.-> n_attention_economics
    n_design_a_habit_environment -.-> n_habit_loops
    n_design_a_personal_daily_system -.-> n_life_system_integration
```

### Stage review and remediation

Chapter 5 contains the stage review. Chapter 8 (14 for math) is the path-end comprehensive review. Stage checkpoint: close the book and run the three retrieval hooks (simplest case / fundamental invariant or model / another context) over the first five chapters’ core concepts. If a checkpoint fails, return to the prerequisite chapter first, then retry the stage review or comprehensive self-check. Follow the prerequisite chain in order.

### Progress checklist

- [ ] 01 Balanced Life: Energy, Rhythm, and Tradeoffs
- [ ] 02 The Second Brain: Giving Memory to a System
- [ ] 03 Writing to Think: Making Ideas Clear
- [ ] 04 Group Collaboration: Making Work Trackable
- [ ] 05 Authenticity: Being Yourself and Being Trustworthy
- [ ] 06 Information and Tools: Not Being Led by Your Tools
- [ ] 07 Life Systems: Habits, Environment, and Choices
- [ ] 08 Practice Comprehensive Review: Putting Methods Back into Daily Life
- [ ] Complete the path practice project: Practice ([full brief](independent_capability.md#path-practice-project-brief-practice))

## Nature

| Chapter | Title | Difficulty | Reading time | Prerequisites | Checkpoint |
|---|---|---|---|---|---|
| [01](nature/01-systems-beauty.md) | The Beauty of Systems: Seeing Feedback Loops | foundational | 11 min | None | Identify feedback loops |
| [02](nature/02-complexity.md) | Complexity: From Local Rules to Emergence | foundational | 7 min | [01-systems-beauty.md](nature/01-systems-beauty.md) | Explain emergence |
| [03](nature/03-ant-mill.md) | Ant Mills: Traps of Collective Behavior | intermediate | 7 min | [02-complexity.md](nature/02-complexity.md) | Identify collective traps |
| [04](nature/04-network-science.md) | Network Science: Connections Shape Spread | intermediate | 8 min | [03-ant-mill.md](nature/03-ant-mill.md) | Analyze spread patterns |
| [05](nature/05-map-is-not-territory.md) | The Map Is Not the Territory: Models and Reality | intermediate | 12 min | [04-network-science.md](nature/04-network-science.md) | Evaluate model limits |
| [06](nature/06-domino-effect-physics.md) | Domino Effects and Physics Basics: Energy, Force, and Tipping Points | advanced | 7 min | [05-map-is-not-territory.md](nature/05-map-is-not-territory.md) | Explain domino physics |
| [07](nature/07-epidemics-evolution-biology.md) | Epidemics, Evolution, and Biology Basics: Spread, Selection, and Adaptation | advanced | 8 min | [06-domino-effect-physics.md](nature/06-domino-effect-physics.md) | Explain R0 and natural selection |
| [08](nature/08-comprehensive-review.md) | Nature Comprehensive Review: Physics, Biology, and Complexity | advanced | 10 min | [07-epidemics-evolution-biology.md](nature/07-epidemics-evolution-biology.md) | Synthesize the Nature path |

```mermaid
flowchart TD
    n_feedback_loops["Feedback loops: positive and negative"]
    n_stocks_and_flows["Stocks and flows"]
    n_identify_feedback_loop["Identify feedback loops"]
    n_map_is_not_territory["The map is not the territory"]
    n_compounding["Compounding"]
    n_emergence["Emergence: the whole is more than the sum of its parts"]
    n_self_organization["Self-organization: order without a conductor"]
    n_explain_emergence["Explain emergence"]
    n_scale_thinking["Scale thinking"]
    n_ant_mill["Ant mill: a positive-feedback trap"]
    n_positive_feedback_trap["Positive-feedback trap"]
    n_identify_collective_trap["Identify collective traps"]
    n_inversion["Inversion"]
    n_network_structure["Network structure: nodes, edges, and degree"]
    n_centrality["Centrality and hubs"]
    n_weak_ties["The strength of weak ties"]
    n_analyze_spread_pattern["Analyze spread patterns"]
    n_probabilistic_thinking["Probabilistic thinking"]
    n_model_reality_gap["The gap between model and reality"]
    n_abstraction["Abstraction and simplification"]
    n_evaluate_model_limits["Evaluate model limits"]
    n_first_principles["First principles"]
    n_domino_effect["Domino effect"]
    n_energy_transfer["Energy transfer and torque"]
    n_critical_point["Tipping point"]
    n_explain_domino_physics["Explain domino physics"]
    n_epidemic_spread["Epidemic spread"]
    n_natural_selection["Natural selection"]
    n_r0["Basic reproduction number R0"]
    n_explain_r0_and_selection["Explain R0 and natural selection"]
    n_path_integration["Path integration: circular causality"]
    n_synthesize_nature["Synthesize the Nature path"]
    n_feedback_loops --> n_emergence
    n_emergence --> n_ant_mill
    n_ant_mill --> n_network_structure
    n_network_structure --> n_model_reality_gap
    n_model_reality_gap --> n_domino_effect
    n_domino_effect --> n_epidemic_spread
    n_epidemic_spread --> n_path_integration
    n_stocks_and_flows -.-> n_feedback_loops
    n_identify_feedback_loop -.-> n_feedback_loops
    n_map_is_not_territory -.-> n_feedback_loops
    n_compounding -.-> n_feedback_loops
    n_self_organization -.-> n_emergence
    n_explain_emergence -.-> n_emergence
    n_scale_thinking -.-> n_emergence
    n_positive_feedback_trap -.-> n_ant_mill
    n_identify_collective_trap -.-> n_ant_mill
    n_inversion -.-> n_ant_mill
    n_centrality -.-> n_network_structure
    n_weak_ties -.-> n_network_structure
    n_analyze_spread_pattern -.-> n_network_structure
    n_probabilistic_thinking -.-> n_network_structure
    n_abstraction -.-> n_model_reality_gap
    n_evaluate_model_limits -.-> n_model_reality_gap
    n_first_principles -.-> n_model_reality_gap
    n_energy_transfer -.-> n_domino_effect
    n_critical_point -.-> n_domino_effect
    n_explain_domino_physics -.-> n_domino_effect
    n_natural_selection -.-> n_epidemic_spread
    n_r0 -.-> n_epidemic_spread
    n_explain_r0_and_selection -.-> n_epidemic_spread
    n_synthesize_nature -.-> n_path_integration
    n_positive_feedback_trap -.-> n_feedback_loops
    n_critical_point -.-> n_model_reality_gap
    n_r0 -.-> n_network_structure
```

### Stage review and remediation

Chapter 5 contains the stage review. Chapter 8 (14 for math) is the path-end comprehensive review. Stage checkpoint: close the book and run the three retrieval hooks (simplest case / fundamental invariant or model / another context) over the first five chapters’ core concepts. If a checkpoint fails, return to the prerequisite chapter first, then retry the stage review or comprehensive self-check. Follow the prerequisite chain in order.

### Progress checklist

- [ ] 01 The Beauty of Systems: Seeing Feedback Loops
- [ ] 02 Complexity: From Local Rules to Emergence
- [ ] 03 Ant Mills: Traps of Collective Behavior
- [ ] 04 Network Science: Connections Shape Spread
- [ ] 05 The Map Is Not the Territory: Models and Reality
- [ ] 06 Domino Effects and Physics Basics: Energy, Force, and Tipping Points
- [ ] 07 Epidemics, Evolution, and Biology Basics: Spread, Selection, and Adaptation
- [ ] 08 Nature Comprehensive Review: Physics, Biology, and Complexity
- [ ] Complete the path practice project: Nature ([full brief](independent_capability.md#path-practice-project-brief-nature))

Return to the [Introduction](introduction.md). For models and values, see [Mental Models](mental_models.md) and [Values](values.md).
