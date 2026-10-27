.. _pmpe-engineering-ethics:

Engineering Ethics, Theories, and Professional Conduct
======================================================

Engineering ethics defines the rules, standards, and philosophical principles
governing technical decision-making. When technical systems control physical
safety, financial transactions, and private communication, software engineers
must possess the ethical reasoning skills needed to resolve complex dilemmas.

Morality, Ethics, and Law
-------------------------

Engineers must understand the distinction between three related concepts:

.. list-table:: Morality vs. Ethics vs. Law
   :header-rows: 1
   :widths: 20 40 40

   * - Domain
     - Definition
     - Application in Engineering
   * - **Morality**
     - Personal or cultural beliefs regarding right and wrong behavior.
     - An individual engineer's personal conscience and cultural values.
   * - **Ethics**
     - Systematic, objective principles and standards of conduct established by
       a profession or philosophical framework to guide decision-making.
     - Professional codes (e.g., ACM/IEEE-CS Code of Ethics), corporate data
       governance policies, and engineering best practices.
   * - **Law**
     - Formal rules established by governing authorities, enforced through state
       penalties, civil suits, and criminal sanctions.
     - Regulations such as GDPR, HIPAA, DMCA, and computer fraud statutes.

.. important::

   An action can be **legal** but **deeply unethical** (e.g., exploiting a legal
   loophole to sell anonymized medical data that can be re-identified). Conversely,
   an action can be **ethical** but technically breach corporate policy or local
   law (e.g., ethical whistleblowing to expose public safety hazards).

Basic Ethical Concepts
----------------------

- **Responsibility:** Accepting the potential costs, duties, and obligations for
  decisions you make.
- **Accountability:** Mechanisms for identifying who took action and who is
  responsible.
- **Liability:** Legal accountability allowing individuals to recover damages
  inflicted by others.
- **Due Process:** A well-defined legal standard ensuring laws are applied fairly
  and individuals have the right to appeal.

The Five-Step Ethical Analysis Framework
----------------------------------------

When confronted with an ethical dilemma, engineers must apply a structured
5-step inquiry rather than reacting emotionally:

.. figure:: assets/ethical-analysis-framework.svg
   :alt: A sequential five-step framework for resolving ethical dilemmas: 1. Identify facts, 2. Define conflict and values, 3. Identify stakeholders, 4. Identify options, 5. Evaluate consequences.
   :align: center
   :width: 100%
   :class: topic-infographic

   The Five-Step Ethical Analysis provides a structured methodology for resolving technical dilemmas.

1. **Identify and Describe the Facts Clearly:**
   Establish what occurred, who did what, and verify technical logs without
   speculation or prejudice.
2. **Define the Conflict and Identify Higher-Order Values:**
   State the ethical dilemma explicitly. Technical dilemmas rarely involve right
   vs. wrong; they involve competing goods (e.g., User Privacy vs. Security
   Auditing, or Production Speed vs. Thorough Verification).
3. **Identify the Key Stakeholders:**
   Catalog everyone with an interest in the outcome: users, developers, executive
   management, competitors, and the public.
4. **Identify Reasonable Options:**
   Brainstorm multiple courses of action. Avoid false dichotomies ("either ship the
   buggy code or the startup goes bankrupt"). Look for compromise solutions,
   phased rollouts, or technical mitigations.
5. **Identify Potential Consequences:**
   Evaluate the short- and long-term impacts of each option on stakeholders. Test
   the options against candidate ethical principles.

Candidate Ethical Principles
----------------------------

1. **The Golden Rule:**
   *Do unto others as you would have them do unto you.* Put yourself in the place
   of affected users.
2. **Immanuel Kant's Categorical Imperative:**
   *If an action is not right for everyone to take, it is not right for anyone to
   take.* If every software team secretly sold user geolocation data, the practice
   would destroy public trust in all software.
3. **Descartes' Rule of Change (The Slippery Slope Rule):**
   *If an action cannot be taken repeatedly, it is not right to take at all.* An
   action may seem acceptable once, but repeating it sets a dangerous precedent
   that degrades long-term standards.
4. **The Utilitarian Principle:**
   *Take the action that achieves the greatest good for the greatest number.*
   Evaluate the net sum of benefits versus harms across all stakeholders.
5. **The Risk Aversion Principle (Least Harm Rule):**
   *Take the action that produces the least harm or the least potential cost.* Avoid
   options with catastrophic potential downsides, even if their probability is low.
6. **The Ethical "No Free Lunch" Rule:**
   *Assume that virtually all tangible and intangible objects belong to someone
   else unless there is a specific declaration otherwise.* Do not take open source
   code, datasets, or media assets without explicit licensing permission.

Engineering Ethical Theories
----------------------------

Engineering ethics builds upon classical philosophical traditions:

- **Aristotle's Golden Mean (Virtue Ethics):** Moral virtue is a middle state
  between two extremes (deficiency and excess). An engineer balances reckless
  speed (haste) and paralyzed perfectionism (inaction) with disciplined competence.
- **Rights-Based Ethics:** Actions are right when they respect fundamental human
  rights (dignity, bodily integrity, privacy, free expression).
- **Duty-Based Ethics (Deontology):** Actions are right when they adhere to
  inherent duties (truthfulness, keeping contracts, maintaining confidentiality)
  regardless of the outcome.
- **Utilitarianism (Consequentialism):** The morality of an action is judged
  strictly by its consequences and net social utility.

Profession, Professionalism, and Engineer Traits
------------------------------------------------

A **profession** is a specialized occupation requiring extensive intellectual
training, mastery of a discrete body of knowledge, self-regulation, and public
service commitment.

Key Traits of a Responsible Engineer
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Technical Competence:** Maintaining mastery of current languages, tools,
  and security best practices.
- **Intellectual Honesty:** Representing capabilities, software limitations,
  and project risks truthfully without concealment.
- **Moral Autonomy:** The ability to think critically about moral issues and
  apply ethical principles independently, rather than passively obeying orders
  from superiors.
- **Professional Courage:** The willingness to challenge unsafe architectural
  decisions or unethical data practices.

Whistleblowing Protocols
------------------------

**Whistleblowing** is the act of an employee reporting illegal, unethical, or
dangerous practices within an organization to external authorities or the public.
Because whistleblowing carries severe career, financial, and personal risks,
engineers should follow a disciplined escalation protocol (as defined by
philosopher Richard DeGeorge):

1. Exhaust all internal reporting mechanisms: document the issue with objective
   technical evidence and present it to immediate managers.
2. Escalate through the organizational hierarchy up to executive leadership and
   the board of directors.
3. Only go external (to regulatory agencies, law enforcement, or the press) when:

   - The system poses serious, imminent harm to public safety or human life.
   - Internal remedies have been completely exhausted or actively concealed.
   - The engineer possesses verifiable, documented evidence that would convince
     an impartial observer.
   - Going public has a realistic probability of preventing the harm.

Professional Codes of Conduct
-----------------------------

Professional engineering organizations establish formal codes of ethics to define
the standards of the profession and support individual practitioners.

The ACM and IEEE Codes of Ethics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **ACM Code of Ethics and Professional Conduct** and the **IEEE Code of Ethics**
mandate that computing professionals:

- Contribute to society and human well-being, acknowledging that all people are
  stakeholders in computing.
- Avoid harm, including physical injury, emotional distress, and destruction of
  property or data.
- Be honest and trustworthy, representing system capabilities and limitations
  truthfully.
- Respect privacy, intellectual property, and confidentiality agreements.
- Maintain high standards of professional competence, conduct, and ethical practice.

The ACM/IEEE-CS Software Engineering Code of Ethics
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Jointly developed by the ACM and IEEE Computer Society, this standard outlines
**Eight Ethical Principles** governing software development:

1. **Public:** Software engineers shall act consistently with the public interest.
2. **Client and Employer:** Software engineers shall act in a manner that is in
   the best interests of their client and employer, consistent with the public interest.
3. **Product:** Software engineers shall ensure that their products and related
   modifications meet the highest professional standards possible.
4. **Judgment:** Software engineers shall maintain integrity and independence in
   their professional judgment.
5. **Management:** Software engineering managers and leaders shall subscribe to
   and promote an ethical approach to the management of software development and
   maintenance.
6. **Profession:** Software engineers shall advance the integrity and reputation
   of the profession consistent with the public interest.
7. **Colleagues:** Software engineers shall be fair to and supportive of their
   colleagues.
8. **Self:** Software engineers shall participate in lifelong learning regarding
   the practice of their profession and promote an ethical approach to the
   practice of the profession.

Global Environmental and Computer Ethics
----------------------------------------

- **Green Computing & Data Center Efficiency:** Hyperscale cloud facilities and
  cryptocurrency mining consume massive electrical power and water for cooling.
  Engineers have an ethical obligation to optimize algorithmic efficiency, adopt
  energy-efficient architectures, and reduce unnecessary compute cycles.
- **E-Waste Management:** Obsolete electronics leach toxic heavy metals (lead,
  mercury, cadmium) into landfills, often exported to developing nations. Systems
  should be designed for backward compatibility, modular upgrades, and extended
  hardware lifetimes.
- **Moral Leadership:** Technical professionals must actively participate in
  public discourse, regulatory advisory panels, and standard bodies to guide the
  responsible stewardship of artificial intelligence, automated weapons, and
  biotechnology.

Related Topics
--------------

- :doc:`index` — Overview of Project Management and Professional Ethics.
- :doc:`information_systems_ethics` — Five moral dimensions, privacy, and intellectual property.
- :doc:`fundamentals` — Stakeholder management and team conflict resolution.
- :doc:`project_control_cycle` — Performance tracking and accountability.
- :doc:`applied_scenarios` — 50 applied scenario-based case studies and problem sets.
- :doc:`../software_testing/software_quality` — Quality attributes, defect prevention, and ethics in testing.

References
----------

- Martin, M. W., & Schinzinger, R. *Ethics in Engineering*. McGraw-Hill.
- ACM. *ACM Code of Ethics and Professional Conduct*. https://www.acm.org/code-of-ethics
- IEEE Computer Society & ACM. *Software Engineering Code of Ethics and Professional Practice*.
- DeGeorge, R. T. *Business Ethics*. Pearson.
