.. _engineering-mathematics-differential-equations:

============================================================
Differential Equations and Dynamical Systems Modeling
============================================================

.. figure:: assets/first-order-ode-methods-and-physical-models.svg
   :alt: First-order differential equation analytical techniques including integrating factors and Bernoulli reduction alongside physical transient responses in Newton cooling and RL circuits.
   :align: center
   :width: 100%
   :class: topic-infographic

   Analytical integration methods for first-order ODEs and physical transient dynamics.

Overview
--------

Differential equations describe rates of change across physical space and time.
They model dynamic systems in every branch of engineering: electrical circuit
transients, heat dissipation, mechanical vibrations, chemical kinetics, and control
feedback loops.

This guide provides a comprehensive development of first-order analytical methods,
physical modeling (Newtonian cooling and series RL circuits), exact differential fields,
orthogonal trajectories, higher-order linear equations (CF and PI operator mechanics),
the method of Variation of Parameters, and variable-coefficient transformations
(Cauchy-Euler and Legendre forms).

First-Order Linear Differential Equations
-----------------------------------------

The standard form of a first-order linear ordinary differential equation (ODE) is:

.. math::

   \frac{dy}{dx} + P(x) y = Q(x)

Where :math:`P(x)` and :math:`Q(x)` are continuous functions of :math:`x`.

Integrating Factor Derivation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

To solve this equation, multiply both sides by an unknown non-zero **integrating factor** :math:`\mu(x)`:

.. math::

   \mu(x) \frac{dy}{dx} + \mu(x) P(x) y = \mu(x) Q(x)

We require the left side to match the product rule expansion of :math:`\frac{d}{dx}[\mu(x) y] = \mu \frac{dy}{dx} + \frac{d\mu}{dx} y`.
Equating coefficients of :math:`y`:

.. math::

   \frac{d\mu}{dx} = P(x) \mu(x) \implies \frac{d\mu}{\mu} = P(x) dx \implies \ln \mu(x) = \int P(x) dx \implies \mu(x) = e^{\int P(x) dx}

Substituting :math:`\mu(x)` back into the differential equation transforms it into an exact derivative:

.. math::

   \frac{d}{dx}[\mu(x) y] = \mu(x) Q(x)

Integrating both sides with respect to :math:`x`:

.. math::

   \mu(x) y(x) = \int \mu(x) Q(x) dx + C \implies y(x) = \frac{1}{\mu(x)} \left[ \int \mu(x) Q(x) dx + C \right]

First-Order Linear Walkthrough
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Solve the initial value problem :math:`y' + y = 1`:

1. Identify coefficients: :math:`P(x) = 1`, :math:`Q(x) = 1`.
2. Compute the integrating factor:

   .. math::

      \mu(x) = e^{\int 1 dx} = e^x

3. Apply product rule integration:

   .. math::

      \frac{d}{dx}[e^x y] = e^x \implies e^x y = \int e^x dx + C = e^x + C

4. Isolate :math:`y(x)`:

   .. math::

      y(x) = 1 + C e^{-x}

As :math:`x \to \infty`, the transient term :math:`C e^{-x}` decays exponentially to zero,
leaving the steady-state equilibrium solution :math:`y = 1`.

Bernoulli Differential Equations
--------------------------------

A **Bernoulli equation** is a non-linear first-order differential equation of the form:

.. math::

   \frac{dy}{dx} + P(x) y = Q(x) y^n, \quad n \ne 0, \, 1

When :math:`n = 0`, the equation is linear; when :math:`n = 1`, it is separable.
For all other :math:`n`, the equation is rendered linear through a non-linear substitution.

Transformation to Linear Form
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. Divide both sides by :math:`y^n`:

   .. math::

      y^{-n} \frac{dy}{dx} + P(x) y^{1-n} = Q(x)

2. Introduce the substitution variable :math:`v = y^{1-n}`. Its derivative via the chain rule is:

   .. math::

      \frac{dv}{dx} = (1 - n) y^{-n} \frac{dy}{dx} \implies y^{-n} \frac{dy}{dx} = \frac{1}{1 - n} \frac{dv}{dx}

3. Substitute :math:`v` and :math:`\frac{dv}{dx}` into the equation:

   .. math::

      \frac{1}{1 - n} \frac{dv}{dx} + P(x) v = Q(x) \implies \frac{dv}{dx} + (1 - n) P(x) v = (1 - n) Q(x)

This is a standard first-order linear ODE in :math:`v(x)`, which is solvable via the integrating factor method.

Bernoulli Walkthrough
~~~~~~~~~~~~~~~~~~~~~

Solve :math:`y' + y = x y^2`:

1. Here :math:`P(x) = 1`, :math:`Q(x) = x`, and :math:`n = 2`.
2. Divide by :math:`y^2`:

   .. math::

      y^{-2} y' + y^{-1} = x

3. Set :math:`v = y^{1-2} = y^{-1} = \frac{1}{y}`. Differentiating gives :math:`v' = -y^{-2} y' \implies y^{-2} y' = -v'`.
4. Substitute into the ODE:

   .. math::

      -v' + v = x \implies v' - v = -x

5. Compute the integrating factor for :math:`v`:

   .. math::

      \mu(x) = e^{\int -1 dx} = e^{-x} \implies \frac{d}{dx}[e^{-x} v] = -x e^{-x}

6. Integrate by parts (:math:`\int -x e^{-x} dx = x e^{-x} + e^{-x} + C`):

   .. math::

      e^{-x} v = (x + 1)e^{-x} + C \implies v(x) = x + 1 + C e^x

7. Substitute back :math:`y = \frac{1}{v}`:

   .. math::

      y(x) = \frac{1}{x + 1 + C e^x}

Always inspect intervals where division by :math:`y` is valid; separately verify :math:`y = 0` as a trivial singular solution.

Exact Differential Equations and Integrating Factors
----------------------------------------------------

A first-order differential expression written in Pfaffian form:

.. math::

   M(x, y) dx + N(x, y) dy = 0

is **exact** if the expression matches the total differential :math:`dF = \frac{\partial F}{\partial x} dx + \frac{\partial F}{\partial y} dy = 0`
of some underlying scalar potential function :math:`F(x, y)`.

Exactness Criterion (Clairaut's Condition)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

By Clairaut's theorem on the equality of mixed second partial derivatives
(:math:`\frac{\partial^2 F}{\partial y \partial x} = \frac{\partial^2 F}{\partial x \partial y}`), the differential
equation is exact if and only if:

.. math::

   \frac{\partial M}{\partial y} = \frac{\partial N}{\partial x}

When exact, the general solution is the level curves of the potential function: :math:`F(x, y) = C`.

Exact Equation Walkthrough
~~~~~~~~~~~~~~~~~~~~~~~~~~

Solve :math:`(2xy + 1) dx + x^2 dy = 0`:

1. Identify components: :math:`M(x, y) = 2xy + 1`, :math:`N(x, y) = x^2`.
2. Test exactness:

   .. math::

      \frac{\partial M}{\partial y} = 2x, \quad \frac{\partial N}{\partial x} = 2x \implies \frac{\partial M}{\partial y} = \frac{\partial N}{\partial x} = 2x

3. Integrate :math:`M` with respect to :math:`x`:

   .. math::

      F(x, y) = \int (2xy + 1) dx = x^2 y + x + g(y)

4. Differentiate :math:`F` with respect to :math:`y` and equate to :math:`N(x, y)`:

   .. math::

      \frac{\partial F}{\partial y} = x^2 + g'(y) = x^2 \implies g'(y) = 0 \implies g(y) = C_0

5. Assemble the implicit general solution:

   .. math::

      x^2 y + x = C

Non-Exact Integrating Factors
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When :math:`M_y \ne N_x`, an integrating factor :math:`\mu(x, y)` can render the equation exact:

- **Single-variable factor in :math:`x`**: If :math:`\frac{M_y - N_x}{N} = g(x)` depends only on :math:`x`:

  .. math::

     \mu(x) = e^{\int g(x) dx}

- **Single-variable factor in :math:`y`**: If :math:`\frac{N_x - M_y}{M} = h(y)` depends only on :math:`y`:

  .. math::

     \mu(y) = e^{\int h(y) dy}

Orthogonal Trajectories
-----------------------

An **orthogonal trajectory** is a curve that intersects every member of a given family
of curves at right angles (:math:`90^\circ`). In engineering, orthogonal trajectories represent
equipotential lines across electric field streamlines, or thermal isotherms across heat flux vectors.

Methodology
~~~~~~~~~~~

1. Given a family of curves :math:`F(x, y, C) = 0`, eliminate parameter :math:`C` by differentiation to find:

   .. math::

      \frac{dy}{dx} = f(x, y)

2. The orthogonal family must have perpendicular slopes (:math:`m_1 m_2 = -1`):

   .. math::

      \left(\frac{dy}{dx}\right)_{\perp} = -\frac{1}{f(x, y)}

3. Integrate the resulting differential equation to obtain the orthogonal family.

Orthogonal Trajectory Walkthrough
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Find the orthogonal trajectories of the family of straight lines passing through the origin:

.. math::

   y = C x

1. Differentiate: :math:`\frac{dy}{dx} = C`. Eliminate :math:`C = \frac{y}{x}`:

   .. math::

      \frac{dy}{dx} = \frac{y}{x}

2. Set the orthogonal slope:

   .. math::

      \left(\frac{dy}{dx}\right)_{\perp} = -\frac{x}{y}

3. Separate variables and integrate:

   .. math::

      y dy = -x dx \implies x dx + y dy = 0 \implies \frac{x^2}{2} + \frac{y^2}{2} = c \implies x^2 + y^2 = K

The orthogonal trajectories of radial rays originating from the origin are **concentric circles**.

First-Order Physical Models
---------------------------

Newton's Law of Cooling
~~~~~~~~~~~~~~~~~~~~~~~

Newton's empirical law states that the rate of heat exchange between an object and its surrounding
medium is proportional to the instantaneous temperature difference:

.. math::

   \frac{dT}{dt} = -k(T - T_a)

Where :math:`T(t)` is object temperature, :math:`T_a` is ambient temperature, and :math:`k > 0` is the thermal
cooling constant.

Separating variables:

.. math::

   \frac{dT}{T - T_a} = -k dt \implies \ln(T - T_a) = -kt + C_0 \implies T(t) = T_a + (T_0 - T_a)e^{-kt}

Where :math:`T_0 = T(0)` is the initial temperature at :math:`t = 0`.

**Calculation Example**: A heated metal component with initial temperature :math:`T_0 = 80^\circ\text{C}` is
immersed in an ambient room at :math:`T_a = 20^\circ\text{C}`. Given cooling coefficient :math:`k = 0.1\text{ min}^{-1}`,
compute the temperature after :math:`t = 10\text{ min}`:

.. math::

   T(10) = 20 + (80 - 20)e^{-0.1 \times 10} = 20 + 60 e^{-1} \approx 20 + 60(0.36788) \approx 42.07^\circ\text{C} \approx 42.1^\circ\text{C}

Series RL Electric Circuit Transients
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Applying Kirchhoff's Voltage Law (KVL) around a series loop containing an inductor :math:`L`,
a resistor :math:`R`, and a constant DC voltage source :math:`E`:

.. math::

   L \frac{di}{dt} + R i = E \implies \frac{di}{dt} + \left(\frac{R}{L}\right) i = \frac{E}{L}

Using the integrating factor :math:`\mu(t) = e^{(R/L)t}`:

.. math::

   \frac{d}{dt}\left[ e^{(R/L)t} i \right] = \frac{E}{L} e^{(R/L)t} \implies e^{(R/L)t} i(t) = \frac{E}{R} e^{(R/L)t} + C \implies i(t) = \frac{E}{R} + C e^{-(R/L)t}

With initial rest condition :math:`i(0) = 0`, we find :math:`C = -\frac{E}{R}`:

.. math::

   i(t) = \frac{E}{R} \left( 1 - e^{-Rt/L} \right) = I_{\text{steady}} \left( 1 - e^{-t/\tau} \right)

Where :math:`\tau = \frac{L}{R}` is the inductive circuit **time constant**.

**Calculation Example**: For :math:`L = 2\text{ H}`, :math:`R = 4\ \Omega`, and :math:`E = 10\text{ V}`:

.. math::

   I_{\text{steady}} = \frac{10\text{ V}}{4\ \Omega} = 2.5\text{ A}, \quad \tau = \frac{2}{4} = 0.5\text{ s} \implies \frac{R}{L} = 2\text{ s}^{-1}

The transient current trajectory is:

.. math::

   i(t) = 2.5 \left( 1 - e^{-2t} \right)\text{ A}

At :math:`t = 0`, current is :math:`0\text{ A}`. As :math:`t \to \infty`, current approaches the steady-state
limit of :math:`2.5\text{ A}`.

Higher-Order Linear ODEs: CF + PI Superposition
-----------------------------------------------

.. figure:: assets/higher-order-odes-and-variable-transforms.svg
   :alt: Higher-order linear differential equation solutions using Complementary Functions and Particular Integrals alongside Cauchy-Euler and Legendre variable transformations.
   :align: center
   :width: 100%
   :class: topic-infographic

   Operator superposition, auxiliary root classification, and variable-to-constant coefficient transformations.

A general :math:`n`-th order linear differential equation with constant coefficients is represented
compactly using differential operator notation :math:`D = \frac{d}{dx}`:

.. math::

   F(D) y = R(x), \quad \text{where } F(D) = a_n D^n + a_{n-1} D^{n-1} + \dots + a_1 D + a_0

By the **Superposition Principle**, the general solution is:

.. math::

   y(x) = y_c(x) + y_p(x) = \text{CF} + \text{PI}

- **Complementary Function (CF)**: Solves the homogeneous equation :math:`F(D) y = 0`.
- **Particular Integral (PI)**: Any single specific solution satisfying :math:`F(D) y_p = R(x)`.

Auxiliary (Characteristic) Equation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Substitute trial solution :math:`y = e^{mx}` into :math:`F(D) y = 0` to form the polynomial equation :math:`F(m) = 0`:

.. list-table:: Complementary Function Root Classifications
   :header-rows: 1
   :widths: 25 35 40

   * - Root Structure
     - Auxiliary Roots :math:`F(m) = 0`
     - Complementary Function (CF)
   * - **Distinct Real**
     - :math:`m_1 \ne m_2 \in \mathbb{R}`
     - :math:`C_1 e^{m_1 x} + C_2 e^{m_2 x}`
   * - **Repeated Real**
     - :math:`m_1 = m_2 = m` (multiplicity :math:`r`)
     - :math:`(C_1 + C_2 x + \dots + C_r x^{r-1}) e^{mx}`
   * - **Complex Conjugate**
     - :math:`m = \alpha \pm i \beta`
     - :math:`e^{\alpha x} (C_1 \cos \beta x + C_2 \sin \beta x)`

Particular Integral for Exponential Drivers (:math:`R(x) = e^{ax}`)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Because :math:`D^k e^{ax} = a^k e^{ax}`, the operator satisfies :math:`F(D) e^{ax} = F(a) e^{ax}`.
Therefore, when :math:`F(a) \ne 0`:

.. math::

   \text{PI} = \frac{1}{F(D)} e^{ax} = \frac{e^{ax}}{F(a)}

When :math:`F(a) = 0` (resonance condition), apply the shifted derivative rule:

.. math::

   \text{PI} = \frac{x^k e^{ax}}{F^{(k)}(a)}

Higher-Order Walkthrough
~~~~~~~~~~~~~~~~~~~~~~~~

Solve :math:`y'' - 3y' + 2y = e^{3x}`:

1. Form the auxiliary equation:

   .. math::

      F(m) = m^2 - 3m + 2 = (m - 1)(m - 2) = 0 \implies m_1 = 1, \, m_2 = 2

2. Construct the complementary function:

   .. math::

      \text{CF} = C_1 e^x + C_2 e^{2x}

3. Compute the particular integral for :math:`a = 3`:

   .. math::

      F(3) = 3^2 - 3(3) + 2 = 9 - 9 + 2 = 2 \ne 0 \implies \text{PI} = \frac{e^{3x}}{F(3)} = \frac{1}{2} e^{3x}

4. Assemble the general solution:

   .. math::

      y(x) = C_1 e^x + C_2 e^{2x} + \frac{1}{2} e^{3x}

Method of Variation of Parameters
---------------------------------

For a second-order linear equation with arbitrary forcing function :math:`g(x)`:

.. math::

   y'' + P(x) y' + Q(x) y = g(x)

where :math:`y_1(x)` and :math:`y_2(x)` are known linearly independent solutions of the homogeneous equation,
the method of **Variation of Parameters** determines :math:`y_p(x)` without requiring undetermined coefficients.

Wronskian Determinant
~~~~~~~~~~~~~~~~~~~~~

The Wronskian of :math:`y_1` and :math:`y_2` is:

.. math::

   W(y_1, y_2) = \begin{vmatrix} y_1 & y_2 \\ y_1' & y_2' \end{vmatrix} = y_1 y_2' - y_2 y_1' \ne 0

Particular Integral Formula
~~~~~~~~~~~~~~~~~~~~~~~~~~~

The particular solution is given directly by:

.. math::

   y_p(x) = -y_1(x) \int \frac{y_2(x) g(x)}{W(x)} dx + y_2(x) \int \frac{y_1(x) g(x)}{W(x)} dx

Variation of Parameters Walkthrough
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Solve :math:`y'' + y = \tan x`:

1. Homogeneous equation :math:`y'' + y = 0` yields :math:`m^2 + 1 = 0 \implies m = \pm i`.
   Independent solutions are :math:`y_1 = \cos x` and :math:`y_2 = \sin x`.
2. Compute the Wronskian:

   .. math::

      W(\cos x, \sin x) = (\cos x)(\cos x) - (\sin x)(-\sin x) = \cos^2 x + \sin^2 x = 1

3. Evaluate the coefficient integrals with :math:`g(x) = \tan x`:

   .. math::

      u_1(x) = -\int \frac{\sin x \tan x}{1} dx = -\int \frac{\sin^2 x}{\cos x} dx = -\int \frac{1 - \cos^2 x}{\cos x} dx = -\ln|\sec x + \tan x| + \sin x

   .. math::

      u_2(x) = \int \frac{\cos x \tan x}{1} dx = \int \sin x dx = -\cos x

4. Assemble :math:`y_p = u_1 y_1 + u_2 y_2`:

   .. math::

      y_p = [-\ln|\sec x + \tan x| + \sin x]\cos x - \cos x \sin x = -\cos x \ln|\sec x + \tan x|

5. Complete general solution:

   .. math::

      y(x) = C_1 \cos x + C_2 \sin x - \cos x \ln|\sec x + \tan x|

Cauchy-Euler Differential Equations
-----------------------------------

A **Cauchy-Euler (equidimensional)** equation has variable coefficients proportional to powers of :math:`x`:

.. math::

   x^2 \frac{d^2 y}{dx^2} + a x \frac{dy}{dx} + b y = g(x), \quad x > 0

Logarithmic Coordinate Transformation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Substitute :math:`t = \ln x \iff x = e^t`. Let :math:`Y(t) = y(e^t)`.
Using the chain rule:

.. math::

   \frac{dy}{dx} = \frac{dY}{dt} \frac{dt}{dx} = \frac{1}{x} \frac{dY}{dt} \implies x \frac{dy}{dx} = \frac{dY}{dt} = Y'

Differentiating once more with product and chain rules:

.. math::

   \frac{d^2 y}{dx^2} = \frac{d}{dx}\left[ \frac{1}{x} Y' \right] = -\frac{1}{x^2} Y' + \frac{1}{x} \frac{dY'}{dt} \frac{dt}{dx} = \frac{1}{x^2}(Y'' - Y') \implies x^2 \frac{d^2 y}{dx^2} = Y'' - Y'

Substituting these expressions into the ODE converts it into a constant-coefficient ODE in :math:`t`:

.. math::

   (Y'' - Y') + a Y' + b Y = g(e^t) \implies Y'' + (a - 1)Y' + bY = G(t)

Cauchy-Euler Walkthrough
~~~~~~~~~~~~~~~~~~~~~~~~

Solve :math:`x^2 y'' + x y' = 0` for :math:`x > 0`:

1. Substitute :math:`t = \ln x`:

   .. math::

      (Y'' - Y') + Y' = 0 \implies Y''(t) = 0

2. Integrating twice yields:

   .. math::

      Y(t) = C_1 + C_2 t

3. Substitute back :math:`t = \ln x`:

   .. math::

      y(x) = C_1 + C_2 \ln x

Legendre's Linear Differential Equations
----------------------------------------

**Legendre's linear equation** generalizes the Cauchy-Euler form from powers of :math:`x` to
powers of a shifted and scaled affine term :math:`(ax + b)`:

.. math::

   (ax + b)^2 \frac{d^2 y}{dx^2} + p_1 (ax + b) \frac{dy}{dx} + p_2 y = X(x), \quad ax + b > 0

Affine Variable Transformation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Set :math:`z = \ln(ax + b) \iff ax + b = e^z`, where :math:`Y(z) = y(x)`.
Applying the chain rule with :math:`\frac{dz}{dx} = \frac{a}{ax + b}`:

.. math::

   \frac{dy}{dx} = \frac{dY}{dz} \frac{dz}{dx} = \frac{a}{ax + b} Y' \implies (ax + b) y' = a Y'

Differentiating again:

.. math::

   \frac{d^2 y}{dx^2} = \frac{d}{dx}\left[ \frac{a}{ax + b} Y' \right] = -\frac{a^2}{(ax + b)^2} Y' + \frac{a^2}{(ax + b)^2} Y'' \implies (ax + b)^2 y'' = a^2 (Y'' - Y')

This transformation reduces the equation directly to a constant-coefficient differential equation in :math:`z`.

Legendre Walkthrough
~~~~~~~~~~~~~~~~~~~~

Solve :math:`(2x + 1)^2 y'' + 3(2x + 1) y' + 2y = 0` for :math:`2x + 1 > 0`:

1. Identify parameters: :math:`a = 2, \, b = 1`.
2. Apply coordinate transform :math:`z = \ln(2x + 1)`:

   .. math::

      (2x + 1) y' = 2 Y', \quad (2x + 1)^2 y'' = 2^2 (Y'' - Y') = 4(Y'' - Y')

3. Substitute into the differential equation:

   .. math::

      4(Y'' - Y') + 3(2 Y') + 2Y = 0 \implies 4Y'' - 4Y' + 6Y' + 2Y = 0 \implies 4Y'' + 2Y' + 2Y = 0

4. Simplify by dividing by 2:

   .. math::

      2Y'' + Y' + Y = 0

5. Form the auxiliary equation :math:`2m^2 + m + 1 = 0`:

   .. math::

      m = \frac{-1 \pm \sqrt{1^2 - 4(2)(1)}}{2(2)} = \frac{-1 \pm \sqrt{-7}}{4} = -\frac{1}{4} \pm i \frac{\sqrt{7}}{4}

6. Express :math:`Y(z)` using complex conjugate root principles:

   .. math::

      Y(z) = e^{-z/4} \left[ C_1 \cos\left( \frac{\sqrt{7}}{4} z \right) + C_2 \sin\left( \frac{\sqrt{7}}{4} z \right) \right]

7. Substitute back :math:`z = \ln(2x + 1)`:

   .. math::

      y(x) = (2x + 1)^{-1/4} \left[ C_1 \cos\left( \frac{\sqrt{7}}{4} \ln(2x + 1) \right) + C_2 \sin\left( \frac{\sqrt{7}}{4} \ln(2x + 1) \right) \right]

The substitution works on any interval where the affine argument satisfies :math:`ax + b > 0`.
Cauchy-Euler equations represent the special case where :math:`a = 1` and :math:`b = 0`.

Related Topics
--------------

- For matrix representations, systems, and eigenspaces, see :doc:`linear_algebra`.
- For operational s-domain transforms and initial value problems, see :doc:`laplace_transforms`.
- For process scheduling and algorithmic simulations, see :doc:`../operating_system/index`.
- For numerical data models and predictive equations, see :doc:`../data_analytics/machine_learning/data_and_model_training`.
