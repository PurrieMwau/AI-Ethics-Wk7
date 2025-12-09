PART 1: THEORETICAL UNDERSTANDING (30%)
Q1: ALGORITHIMIC BIAS (DEFINATION + 2 examples)
Algorithmic bias is systematic and unfair discrimination that arises from the data, design, or deployment of AI systems, causing them to perform differently for different groups in ways that disadvantage some of them.

Example 1 – Hiring systems: An AI recruiting tool trained on historical data from a male-dominated workforce may learn to penalize resumes that contain signals associated with women (e.g., women’s colleges, certain activities), resulting in fewer female candidates being shortlisted.

Example 2 – Facial recognition: A facial recognition system trained mostly on lighter-skinned faces may have significantly higher error rates for darker-skinned individuals, leading to misidentification, especially when used in policing or security contexts.

Q2: TRANSPARENCY VS EXPLAINABILITY (DIFFERENCE + IMPORTANCE)
Transparency in AI refers to how open and clear the overall system is: what data is used, how the model was trained, what features are considered, and who is responsible for it. It is about visibility into the process and governance around the AI system.

Explainability focuses on understanding why a specific decision or prediction was made. It answers questions like, “Why was this loan application rejected?” or “Why was this person flagged as high risk?”

Both are important because:

Transparency builds trust, supports accountability, and allows regulators, users, and auditors to understand how the system operates at a high level.

Explainability allows affected individuals and decision‑makers to challenge or correct unfair outcomes and to verify that decisions are reasonable, non‑discriminatory, and aligned with ethical and legal standards.

Q3: IMPACT OF GDPR ON AI DEVELOPMENT IN THE EU
GDPR significantly shapes AI development in the EU by imposing strict rules on how personal data is collected, processed, stored, and shared. Developers must obtain explicit, informed consent for data use, minimize data collection, and ensure data security. Individuals have rights such as access, rectification, deletion (“right to be forgotten”), and the right to object to certain types of automated processing.

For AI systems, this means:

Models must be designed with privacy by design and by default.

Training data containing personal information must be handled carefully, often requiring anonymization or pseudonymization.

In high‑impact automated decision‑making, individuals may have a right to an explanation and to contest decisions, influencing how AI models are deployed and documented.

ETHICAL PRINCIPLES MATCHING
A) Justice → Fair distribution of AI benefits and risks.

B) Non‑maleficence → Ensuring AI does not harm individuals or society.

C) Autonomy → Respecting users’ right to control their data and decisions.

D) Sustainability → Designing AI to be environmentally friendly.

PART 2: CASE STUDY ANALYSIS (40%)
CASE 1: BIASED HIRING TOOL (Amazon example)
1. Source of bias

The main source of bias was the training data. The model was trained on historical hiring data from a male‑dominated tech workforce. Because past decisions favored male candidates, the AI learned patterns that associated being male (or having male‑associated features in the resume) with being a “better” candidate, and penalized features more common in women’s resumes.

Bias may also have been reinforced by feature design, where certain keywords, schools, or experiences indirectly encoded gender correlations without explicit awareness.

2. Three fixes to make the tool fairer

Debias the training data and labels: Re‑sample or reweight the dataset to reduce historical biases, remove obviously discriminatory patterns, and ensure that qualified candidates from underrepresented groups are adequately represented.

Remove or transform sensitive and proxy features: Explicitly exclude gender and clear proxies (e.g., certain organizations, phrasing, activities strongly correlated with gender) and use fairness-aware preprocessing to adjust feature distributions so that predictions do not systematically disadvantage one gender.

Apply fairness-aware learning and regular auditing: Use algorithms and constraints that enforce fairness metrics (e.g., equal opportunity or demographic parity). Regularly audit outcomes by gender and other protected attributes, and combine algorithmic screening with human review to catch unfair patterns.

3. Metrics to evaluate fairness after correction

- Demographic parity: Compare the rate at which male and female applicants are shortlisted or recommended by the model.

- Equal opportunity / equalized odds: Compare true positive rates and false negative rates across genders (e.g., qualified women vs qualified men being recommended).

- Disparate impact ratio: Check whether the selection rate for one gender is at least 80% of the rate for the other (the “four‑fifths rule” often used in fairness assessments).

CASE 2: Facial Recognition in Policing
1. Ethical risks

- Wrongful arrests and legal consequences: 
Higher misidentification rates for minorities can lead to innocent people being stopped, questioned, or arrested based on faulty matches, undermining justice and trust in law enforcement.

- Discrimination and civil rights violations: 
Unequal error rates reinforce existing social and racial inequalities, disproportionately targeting certain communities and contributing to systemic discrimination.

- Privacy and surveillance concerns: 
Mass deployment of facial recognition enables pervasive tracking of individuals’ movements and associations, chilling free expression and assembly, and eroding privacy in public spaces.

- Lack of recourse and opacity: 
Individuals may not know they were identified by an opaque system or have any practical way to challenge or correct errors.

2. Policies for responsible deployment

- Strict use limitations and purpose restriction: Limit facial recognition in policing to clearly defined, high‑stakes use cases (e.g., serious crimes), forbid mass, real‑time public surveillance, and ban use for political or protest monitoring.

- Mandatory accuracy and fairness benchmarks: Require independent testing and certification before deployment, with minimum accuracy standards across demographic groups and periodic re‑evaluation. Systems that show significant bias should not be deployed.

- Human‑in‑the‑loop and no “sole basis” rule: Ensure that facial recognition matches are only used as investigative leads, never as the sole basis for arrest or prosecution. Trained officers must verify and corroborate results with additional evidence.

- Transparency, oversight, and accountability: Mandate public reporting on usage, error rates, and impact. Establish independent oversight bodies to review deployments, investigate complaints, and enforce sanctions in case of misuse or harm.

PART 4: ETHICAL REFLECTION
Reflection on ethical AI in my own project

In any personal AI project I undertake, I will integrate ethical principles from the very beginning rather than treating them as an afterthought. First, I will clearly define the purpose of the system and identify who might be affected, including vulnerable groups. I will be cautious about the data I use, collecting only what is necessary and avoiding sensitive attributes unless they are explicitly needed for fairness analysis. When personal data is involved, I will ensure informed consent, provide clear explanations of how the data will be used, and allow users to opt out.

I will also evaluate potential bias in the dataset by examining performance across different subgroups and using fairness metrics where applicable. If I detect disparities, I will consider rebalancing the data, adjusting features, or applying fairness‑aware methods. Model choices will balance accuracy with interpretability so that people can understand and challenge decisions. Finally, I will document the system’s limitations, potential risks, and intended use, and avoid deploying it in contexts where harms could outweigh benefits. This mindset helps align my work with principles of justice, non‑maleficence, autonomy, and sustainability.