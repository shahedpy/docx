.. _engineering-mathematics-index:

===================================
Engineering Mathematics Foundations
===================================

.. figure:: assets/engineering-mathematics-topic-map.svg
   :alt: Engineering Mathematics foundations topic map showing three architectural pillars: Linear Algebra, Differential Equations, and Laplace Transforms, unified by state-space models and operational calculus.
   :align: center
   :width: 100%
   :class: topic-infographic

   Core architectural pillars of Engineering Mathematics I: Linear Algebra, Differential Equations, and Laplace Transforms.

.. toctree::
   :maxdepth: 2
   :caption: Core Modules

   linear_algebra
   differential_calculus
   differential_equations
   laplace_transforms

Overview
--------

Engineering Mathematics provides the rigorous mathematical framework underpinning
modern computational systems, physics engines, data analytics, and control theory.
Whether modeling dynamic circuit transients, calculating stress distributions in
structures, rotating 3D graphics meshes, or optimizing loss surfaces in machine learning,
engineering problems fundamentally reduce to systems of linear equations,
differential operators, and operational transforms.

This knowledge base organizes the foundational principles of **Engineering Mathematics I**
into three complementary pillars:

1. **Linear Algebra & Vector Spaces**: The study of multidimensional spaces, matrix
   factorizations, linear transformations, consistency criteria, spectral decompositions,
   and quadratic surface geometry.
2. **Differential Equations & Dynamic Systems**: The formulation and analytical solution
   of first-order and higher-order differential models governing physical rates of change,
   thermal dissipation, circuit currents, and variable-coefficient boundary problems.
3. **Laplace Transforms & Operational Methods**: The operational mapping of time-domain
   differential models into the complex frequency :math:`s`-domain, enabling algebraic
   resolution of initial value problems, transfer function analysis, convolution, and
   discontinuous switching dynamics.

Core Curriculum Map
-------------------

.. list-table:: Engineering Mathematics I Modules
   :header-rows: 1
   :widths: 20 40 40

   * - Domain
     - Core Theoretical Concepts
     - Engineering Applications
   * - **Matrix Structure & Rank**
     - Elementary row operations, Row Echelon Form (REF/RREF), rank invariants, Gauss-Jordan inversion, PAQ canonical normal form.
     - Circuit nodal analysis, network flow conservation, structural stiffness matrices, system solvability checks.
   * - **Linear Systems & Solvability**
     - Rouché-Capelli consistency theorem, augmented matrix ranks, homogeneous nullspaces, non-homogeneous affine translates.
     - Constraint satisfaction, load flow calculations, distributed consensus algorithms, parameter estimation.
   * - **Transformations & Orthogonality**
     - Linear operators :math:`T(x) = Ax`, kernel, image, Rank-Nullity Theorem, orthogonal matrices :math:`Q^T Q = I`, planar rotations.
     - 3D computer graphics, robotic arm kinematics, camera perspective projections, signal orthonormal bases.
   * - **Spectral Theory & Quadratic Forms**
     - Eigenvalues, eigenvectors, Cayley-Hamilton theorem, minimal polynomial, Jordan normal form, orthogonal diagonalization, quadratic form definiteness.
     - Principal Component Analysis (PCA), mechanical resonance frequencies, stability margins, optimization loss landscapes.
   * - **Differential Calculus & Limits**
     - One-sided limits, standard indeterminate limits, continuity conditions, removable/jump/infinite discontinuities, differentiability, product/quotient/chain rules.
     - Gradient descent optimization, instantaneous velocity/rate modeling, tangent-line linearizations, sensitivity analysis.
   * - **First-Order Differential Models**
     - Integrating factors, Bernoulli power transformations, exact differential equations, orthogonal trajectories.
     - Thermal management (Newton cooling), fluid mixing tanks, electric field streamlines, transient charge flows.
   * - **Circuit Dynamics & Transients**
     - First-order RL loops, Kirchhoff's voltage laws, exponential time constant :math:`\tau = L/R`, steady-state asymptotics.
     - Power supply filtering, inductive switching protection, sensor step responses, signal integrity.
   * - **Higher-Order Linear Equations**
     - Complementary Functions (CF), Particular Integrals (PI), differential operator :math:`F(D)`, resonance rules.
     - Mechanical harmonic oscillators, RLC resonance filters, acoustic wave equations, structural damping.
   * - **Advanced Integration & Transforms**
     - Method of Variation of Parameters, Wronskian determinants, Cauchy-Euler equations, Legendre affine forms.
     - Radial heat distribution, spherical wave equations, non-polynomial forcing functions, boundary-layer dynamics.
   * - **Laplace s-Domain Foundations**
     - Integral definition, convergence abscissa, standard transform pairs, frequency s-shift, time-delay shift.
     - Signal spectrum analysis, exponential weighting, transient circuit analysis, filter frequency characterization.
   * - **Operational Calculus & IVPs**
     - Derivative transforms :math:`\mathcal{L}\{f'\} = s F(s) - f(0)`, integral transform, direct algebraic IVP solving.
     - Closed-loop control systems, automated initial condition injection, dynamic stability, analog filter synthesis.
   * - **Discontinuous & Impulse Systems**
     - Heaviside step :math:`u(t - a)`, Dirac delta impulse :math:`\delta(t - a)`, Convolution Theorem :math:`F(s)G(s)`.
     - Delayed electrical switches, shock load damping, impact response, transfer function impulse response.

Recommended Study Progression
-----------------------------

1. **Matrix Foundations**: Begin with :doc:`linear_algebra` to master elementary
   row operations, pivot columns, rank determination, and Gauss-Jordan matrix inversion.
2. **System Consistency**: Study the Rouché-Capelli theorem and distinguish between
   homogeneous nullspace solutions and non-homogeneous affine translations.
3. **Mappings and Subspaces**: Explore linear transformations :math:`T(x) = Ax`, understand
   how the Rank-Nullity theorem balances dimensions, and inspect length-preserving orthogonal maps.
4. **Spectral Decompositions**: Learn eigenvalue mechanics, apply the Cayley-Hamilton theorem
   to compute matrix polynomials and inverses, reduce defective matrices with Jordan Normal Form,
   and classify quadratic forms through diagonalization.
5. **Differential Calculus**: Study :doc:`differential_calculus` for one-sided limits, continuity,
   discontinuity classification, differentiability, and core differentiation rules.
6. **Dynamic Systems**: Transition to :doc:`differential_equations` to solve first-order
   linear and Bernoulli equations using integrating factors.
7. **Physical Transients**: Model real-world physical systems, including thermal cooling
   trajectories and series RL circuit currents.
8. **Operator Methods & Transforms**: Solve higher-order linear ODEs via CF and PI superposition,
   apply the Wronskian in Variation of Parameters, and transform variable-coefficient Cauchy-Euler
   and Legendre equations into constant-coefficient solvable systems.
9. **Operational Laplace Methods**: Advance to :doc:`laplace_transforms` to convert continuous
   differential equations into algebraic :math:`s`-domain polynomials, automatically incorporate
   initial values, and solve systems excited by delayed step inputs and impulses.

Computational and Real-World Synthesis
--------------------------------------

In modern computational engineering, Linear Algebra, Differential Equations, and Laplace Transforms
merge into **state-space and transfer function representations**:

.. math::

   \frac{d\mathbf{x}}{dt} = \mathbf{A} \mathbf{x}(t) + \mathbf{B} \mathbf{u}(t), \quad
   \mathbf{y}(t) = \mathbf{C} \mathbf{x}(t) + \mathbf{D} \mathbf{u}(t)

Taking the Laplace transform with initial state :math:`\mathbf{x}(0)` yields:

.. math::

   s \mathbf{X}(s) - \mathbf{x}(0) = \mathbf{A} \mathbf{X}(s) + \mathbf{B} \mathbf{U}(s) \implies
   \mathbf{X}(s) = (s \mathbf{I} - \mathbf{A})^{-1} \mathbf{x}(0) + (s \mathbf{I} - \mathbf{A})^{-1} \mathbf{B} \mathbf{U}(s)

The matrix resolvent :math:`(s \mathbf{I} - \mathbf{A})^{-1}` unites all three fields:

- The poles of the transfer function occur at the **eigenvalues** of matrix :math:`\mathbf{A}` (Linear Algebra).
- The inverse Laplace transform :math:`\mathcal{L}^{-1}\{(s \mathbf{I} - \mathbf{A})^{-1}\} = e^{\mathbf{A}t}` gives the
  fundamental matrix solution of the homogeneous **differential system** (Differential Equations).
- The algebraic transfer matrix :math:`\mathbf{H}(s) = \mathbf{C}(s \mathbf{I} - \mathbf{A})^{-1}\mathbf{B} + \mathbf{D}`
  governs frequency response, resonance, and closed-loop control stability (Laplace Transforms).

This triad forms the mathematical backbone of engineering science and computational physics.
