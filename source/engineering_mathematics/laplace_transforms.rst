.. _engineering-mathematics-laplace-transforms:

============================================================
Laplace Transforms and Operational Frequency-Domain Methods
============================================================

.. figure:: assets/laplace-transforms-and-s-domain.svg
   :alt: The Laplace transform maps differential equations into algebraic equations in the complex frequency s-domain, allowing closed-loop initial value problem resolution without undetermined integration constants.
   :align: center
   :width: 100%
   :class: topic-infographic

   Forward and inverse Laplace mappings convert calculus operations into algebraic polynomials.

Overview
--------

The **Laplace transform** is an operational integral transform that converts continuous-time
differential equations into algebraic equations in the complex frequency domain :math:`s = \sigma + j\omega`.
Widely applied across electrical engineering, signal processing, mechanical control systems,
and robotics, Laplace methods automatically incorporate initial conditions, handle discontinuous
and impulsive inputs (such as electrical switches and shock loads), and simplify dynamic systems
into rational transfer functions.

This guide develops the core principles of the Laplace transform: foundational definitions,
standard transform pairs, operational theorems (shifting, differentiation, integration),
inverse transforms, the Convolution Theorem, and discontinuous input responses (Heaviside step
and Dirac delta functions).

Definition and Region of Convergence
------------------------------------

The unilateral (one-sided) Laplace transform of a function :math:`f(t)` defined for :math:`t \ge 0` is:

.. math::

   \mathcal{L}\{f(t)\} = F(s) = \int_0^\infty e^{-st} f(t) dt

Where :math:`s` is a complex variable with :math:`\operatorname{Re}(s) = \sigma`.
The integral converges for all :math:`s` whose real part exceeds the **abscissa of convergence**
:math:`\sigma_0` (:math:`\operatorname{Re}(s) > \sigma_0`), where :math:`|f(t)| \le M e^{\sigma_0 t}`
is of exponential order.

Standard Transform Pairs
------------------------

Applying the integral definition establishes the standard operational catalog:

1. **Unit Constant**:

   .. math::

      \mathcal{L}\{1\} = \int_0^\infty e^{-st} (1) dt = \left[ -\frac{e^{-st}}{s} \right]_0^\infty = \frac{1}{s}, \quad (\operatorname{Re}(s) > 0)

2. **Power Monomials**:

   .. math::

      \mathcal{L}\{t\} = \frac{1}{s^2}, \quad \mathcal{L}\{t^n\} = \frac{n!}{s^{n+1}}, \quad (n \in \mathbb{N}, \, \operatorname{Re}(s) > 0)

3. **Exponential Decay and Growth**:

   .. math::

      \mathcal{L}\{e^{at}\} = \int_0^\infty e^{-st} e^{at} dt = \int_0^\infty e^{-(s-a)t} dt = \frac{1}{s - a}, \quad (\operatorname{Re}(s) > a)

4. **Trigonometric Functions**:

   Using Euler's identity :math:`e^{i a t} = \cos at + i \sin at`:

   .. math::

      \mathcal{L}\{e^{i a t}\} = \frac{1}{s - i a} = \frac{s + i a}{s^2 + a^2} = \frac{s}{s^2 + a^2} + i \frac{a}{s^2 + a^2}

   Equating real and imaginary parts:

   .. math::

      \mathcal{L}\{\cos at\} = \frac{s}{s^2 + a^2}, \quad \mathcal{L}\{\sin at\} = \frac{a}{s^2 + a^2}, \quad (\operatorname{Re}(s) > 0)

Linearity Property
~~~~~~~~~~~~~~~~~~

Because integration is linear, the Laplace operator satisfies:

.. math::

   \mathcal{L}\{a f(t) + b g(t)\} = a \mathcal{L}\{f(t)\} + b \mathcal{L}\{g(t)\} = a F(s) + b G(s)

**Example**: Compute :math:`\mathcal{L}\{3 + 2t\}`:

.. math::

   \mathcal{L}\{3 + 2t\} = 3 \mathcal{L}\{1\} + 2 \mathcal{L}\{t\} = \frac{3}{s} + \frac{2}{s^2}

Powers of :math:`t` in the time domain transform directly into inverse powers of :math:`s` in the frequency domain.

Operational Properties: Shifts, Derivatives, and Integrals
----------------------------------------------------------

.. figure:: assets/laplace-properties-convolution-and-discontinuous-signals.svg
   :alt: Operational theorems for Laplace transforms: frequency and time shifts, periodic pulse integrations, the Convolution Theorem, and delayed switching responses.
   :align: center
   :width: 100%
   :class: topic-infographic

   Operational shift properties, periodic pulse integrals, and discontinuous signal responses.

First Shifting Theorem (Frequency Translation)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Multiplying a time-domain function by an exponential weighting factor :math:`e^{at}` shifts its
Laplace transform in the complex :math:`s`-plane:

.. math::

   \mathcal{L}\{e^{at} f(t)\} = \int_0^\infty e^{-st} e^{at} f(t) dt = \int_0^\infty e^{-(s-a)t} f(t) dt = F(s - a)

Second Shifting Theorem (Time Delay)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Delaying a signal by time :math:`a > 0` through the Heaviside unit step function :math:`u(t - a)`
corresponds to multiplication by :math:`e^{-as}` in the :math:`s`-domain:

.. math::

   \mathcal{L}\{u(t - a) f(t - a)\} = e^{-as} F(s)

Transform of Periodic Functions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

If a function :math:`f(t)` is periodic with period :math:`T` (:math:`f(t + T) = f(t)` for all :math:`t \ge 0`),
its transform is determined entirely by integrating over a single period:

.. math::

   \mathcal{L}\{f(t)\} = \frac{\int_0^T e^{-st} f(t) dt}{1 - e^{-sT}}

**Periodic Unit Pulse Example**: Consider a square pulse train of amplitude 1 active during the
first half-period :math:`0 < t < T/2` and 0 during :math:`T/2 < t < T`:

.. math::

   \int_0^T e^{-st} f(t) dt = \int_0^{T/2} e^{-st} dt = \left[ -\frac{e^{-st}}{s} \right]_0^{T/2} = \frac{1 - e^{-sT/2}}{s}

Substituting into the periodic transform formula:

.. math::

   F(s) = \frac{1 - e^{-sT/2}}{s(1 - e^{-sT})}

Multiplication and Division by :math:`t`
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Multiplication by :math:`t`**: Differentiating :math:`F(s)` with respect to :math:`s` brings down a factor of :math:`-t`:

  .. math::

     \mathcal{L}\{t f(t)\} = -F'(s) \iff \mathcal{L}\{t^n f(t)\} = (-1)^n \frac{d^n}{ds^n} F(s)

- **Division by :math:`t`**: Provided :math:`\lim_{t \to 0} \frac{f(t)}{t}` exists:

  .. math::

     \mathcal{L}\left\{\frac{f(t)}{t}\right\} = \int_s^\infty F(u) du

Transform of Derivatives and Initial Value Problems
---------------------------------------------------

The fundamental operational power of Laplace transforms lies in converting derivatives into
algebraic products. Integrating by parts:

.. math::

   \mathcal{L}\{f'(t)\} = \int_0^\infty e^{-st} f'(t) dt = \left[ e^{-st} f(t) \right]_0^\infty + s \int_0^\infty e^{-st} f(t) dt

Assuming :math:`\lim_{t \to \infty} e^{-st} f(t) = 0`:

.. math::

   \mathcal{L}\{f'(t)\} = s F(s) - f(0)

Higher-Order Derivatives
~~~~~~~~~~~~~~~~~~~~~~~~

Extending recursively to higher derivatives:

.. math::

   \mathcal{L}\{f''(t)\} = s^2 F(s) - s f(0) - f'(0)

.. math::

   \mathcal{L}\{f^{(n)}(t)\} = s^n F(s) - s^{n-1} f(0) - s^{n-2} f'(0) - \dots - f^{(n-1)}(0)

Transform of an Integral
~~~~~~~~~~~~~~~~~~~~~~~~

The Laplace transform of a running definite integral divides by :math:`s`:

.. math::

   \mathcal{L}\left\{ \int_0^t f(\tau) d\tau \right\} = \frac{F(s)}{s}

Initial Value Problem (IVP) Walkthrough
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Solve the first-order differential equation with initial rest condition:

.. math::

   y' + 2y = 1, \quad y(0) = 0

1. Apply the Laplace transform to both sides:

   .. math::

      \mathcal{L}\{y'\} + 2 \mathcal{L}\{y\} = \mathcal{L}\{1\}

2. Substitute the derivative transform and the initial value :math:`y(0) = 0`:

   .. math::

      [s Y(s) - 0] + 2 Y(s) = \frac{1}{s} \implies (s + 2) Y(s) = \frac{1}{s}

3. Solve algebraically for :math:`Y(s)`:

   .. math::

      Y(s) = \frac{1}{s(s + 2)}

4. Expand into partial fractions:

   .. math::

      \frac{1}{s(s + 2)} = \frac{A}{s} + \frac{B}{s + 2} \implies 1 = A(s + 2) + B s

   Setting :math:`s = 0 \implies A = 1/2`; setting :math:`s = -2 \implies B = -1/2`:

   .. math::

      Y(s) = \frac{1}{2} \left[ \frac{1}{s} - \frac{1}{s + 2} \right]

5. Invert term by term:

   .. math::

      y(t) = \frac{1}{2} \left( 1 - e^{-2t} \right)

Check verification: :math:`y(0) = \frac{1}{2}(1 - 1) = 0`, and :math:`y' = e^{-2t} \implies y' + 2y = e^{-2t} + (1 - e^{-2t}) = 1`.
The initial condition was satisfied automatically during algebraic manipulation, eliminating
the need to compute indeterminate constants :math:`C_1, C_2`.

Inverse Laplace Transforms and Useful Integrals
-----------------------------------------------

The inverse Laplace transform :math:`\mathcal{L}^{-1}\{F(s)\} = f(t)` recovers the time-domain signal.
In practice, inverse transforms are calculated using partial fractions, completing the square,
and frequency-shifting rather than contour Bromwich integrals.

Completing the Square for Oscillators
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Find the inverse transform of:

.. math::

   F(s) = \frac{1}{(s + 1)^2 + 4}

1. Recognize the denominator form as :math:`(s - a)^2 + \omega^2` with :math:`a = -1` and :math:`\omega = 2`.
2. Recall the sine transform: :math:`\mathcal{L}\{\sin 2t\} = \frac{2}{s^2 + 4}`.
3. Multiply and divide by 2:

   .. math::

      F(s) = \frac{1}{2} \frac{2}{(s + 1)^2 + 2^2}

4. Apply the first shifting property :math:`F(s - a) \leftrightarrow e^{at} f(t)`:

   .. math::

      \mathcal{L}^{-1}\left\{ \frac{1}{(s + 1)^2 + 4} \right\} = \frac{1}{2} e^{-t} \sin(2t)

Evaluating Definite Integrals via Division by :math:`t`
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The division property enables the evaluation of difficult improper definite integrals without
requiring contour integration:

.. math::

   \int_0^\infty e^{-st} \frac{f(t)}{t} dt = \int_s^\infty F(u) du

**Problem**: Evaluate :math:`\int_0^\infty e^{-t} \frac{\sin t}{t} dt`.

1. Identify :math:`f(t) = \sin t`, which has Laplace transform :math:`F(u) = \frac{1}{u^2 + 1}`.
2. The integral corresponds to the Laplace transform of :math:`\frac{\sin t}{t}` evaluated at :math:`s = 1`:

   .. math::

      \mathcal{L}\left\{ \frac{\sin t}{t} \right\} = \int_s^\infty \frac{1}{u^2 + 1} du = \left[ \arctan u \right]_s^\infty = \frac{\pi}{2} - \arctan s

3. Evaluate at :math:`s = 1`:

   .. math::

      \int_0^\infty e^{-t} \frac{\sin t}{t} dt = \frac{\pi}{2} - \arctan(1) = \frac{\pi}{2} - \frac{\pi}{4} = \frac{\pi}{4}

Convolution, Unit Steps, and Impulses
-------------------------------------

The Convolution Theorem
~~~~~~~~~~~~~~~~~~~~~~~

The **convolution** of two causal functions :math:`f(t)` and :math:`g(t)` is:

.. math::

   (f * g)(t) = \int_0^t f(\tau) g(t - \tau) d\tau

The **Convolution Theorem** states that convolution in the time domain corresponds to simple
pointwise multiplication in the frequency domain:

.. math::

   \mathcal{L}\{(f * g)(t)\} = F(s) \cdot G(s) \iff \mathcal{L}^{-1}\{F(s) G(s)\} = (f * g)(t)

**Example**: Find :math:`\mathcal{L}^{-1}\left\{ \frac{1}{s(s + 1)} \right\}` via convolution:

Let :math:`F(s) = \frac{1}{s} \implies f(t) = 1`, and :math:`G(s) = \frac{1}{s + 1} \implies g(t) = e^{-t}`:

.. math::

   (f * g)(t) = \int_0^t (1) e^{-(t - \tau)} d\tau = e^{-t} \int_0^t e^\tau d\tau = e^{-t} (e^t - 1) = 1 - e^{-t}

Heaviside Unit Step Function
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Heaviside unit step function** :math:`u(t - a)` models instantaneous switching:

.. math::

   u(t - a) = \begin{cases}
   0, & t < a \\
   1, & t \ge a
   \end{cases}

Its Laplace transform is:

.. math::

   \mathcal{L}\{u(t - a)\} = \int_a^\infty e^{-st} (1) dt = \frac{e^{-as}}{s}

Dirac Delta Function (Unit Impulse)
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The **Dirac delta function** :math:`\delta(t - a)` represents an idealized instantaneous impulse
(such as an electric surge or a hammer blow) occurring at :math:`t = a`:

.. math::

   \delta(t - a) = 0 \quad (\forall t \ne a), \quad \int_0^\infty \delta(t - a) dt = 1

Using the sifting property :math:`\int_0^\infty f(t) \delta(t - a) dt = f(a)`:

.. math::

   \mathcal{L}\{\delta(t - a)\} = e^{-as}, \quad \mathcal{L}\{\delta(t)\} = 1

Delayed-Step Initial Value Problem
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Solve a circuit switching equation where excitation begins only after a delay of :math:`t = 2\text{ s}`:

.. math::

   y' + y = u(t - 2), \quad y(0) = 0

1. Transform both sides:

   .. math::

      s Y(s) - 0 + Y(s) = \frac{e^{-2s}}{s} \implies (s + 1)Y(s) = \frac{e^{-2s}}{s}

2. Isolate :math:`Y(s)`:

   .. math::

      Y(s) = e^{-2s} \frac{1}{s(s + 1)}

3. Recall :math:`\mathcal{L}^{-1}\left\{ \frac{1}{s(s + 1)} \right\} = 1 - e^{-t}`.
4. By the second shifting theorem (:math:`e^{-as} F(s) \leftrightarrow u(t - a) f(t - a)`):

   .. math::

      y(t) = u(t - 2) \left[ 1 - e^{-(t - 2)} \right]

For :math:`t < 2`, :math:`y(t) = 0`. For :math:`t \ge 2`, the response rises asymptotically
toward 1 according to :math:`1 - e^{-(t - 2)}`.

Integrated Engineering Mathematics Progression
----------------------------------------------

Across the complete Engineering Mathematics I curriculum, the three core pillars form an
interconnected computational progression:

.. math::

   \text{Matrix Rank} \longrightarrow \text{Eigenvector Modal Bases} \longrightarrow \text{Physical Differential Models} \longrightarrow \text{Laplace Frequency Solutions}

1. **Matrix Rank and Systems**: Verifies solvability and determines degrees of freedom in interconnected networks.
2. **Eigenvalues and Diagonalization**: Decouples coupled multivariable state equations into independent modes.
3. **Differential Equations**: Formulates continuous dynamical laws across mechanical, thermal, and electrical domains.
4. **Laplace Transforms**: Solves dynamic initial value problems algebraically, incorporating switches, delay lines, and transfer functions into standard engineering workflows.

Related Topics
--------------

- For matrix rank, normal forms, and eigensystems, see :doc:`linear_algebra`.
- For first-order and higher-order analytical ODE methods, see :doc:`differential_equations`.
- For digital data signal pipelines and analytics, see :doc:`../data_analytics/index`.
