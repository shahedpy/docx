.. _engineering-mathematics-differential-calculus:

=============================================
Differential Calculus: Limits and Derivatives
=============================================

.. figure:: assets/limits-continuity-and-discontinuities.svg
   :alt: Graphical comparison of left-hand and right-hand limits, continuity condition f(a) = lim f(x), and removable, jump, and infinite discontinuities.
   :align: center
   :width: 100%
   :class: topic-infographic

   Limit convergence from left and right, continuity at a point, and the three primary discontinuity types.

Overview
--------

Differential calculus formalizes local rate-of-change analysis, function smoothness, and
tangent-line linear approximation. It forms the analytical foundation for
:doc:`differential_equations`, optimization algorithms, and sensitivity analysis across
physics and machine learning.

This guide develops the core mechanics of limits, one-sided convergence, continuity and
discontinuity classification, differentiability, and standard differentiation rules.

Concept of a Limit
------------------

The **limit** of a function :math:`f(x)` as :math:`x` approaches :math:`a` is the value
:math:`L` that :math:`f(x)` approaches as :math:`x` gets arbitrarily close to :math:`a`
(without requiring :math:`x = a` or even that :math:`f(a)` be defined):

.. math::

   \lim_{x \to a} f(x) = L

Left-Hand and Right-Hand Limits
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Left-Hand Limit (LHL)**: Behavior as :math:`x` approaches :math:`a` from values less than :math:`a` (:math:`x < a`):

  .. math::

     \lim_{x \to a^-} f(x) = L_-

- **Right-Hand Limit (RHL)**: Behavior as :math:`x` approaches :math:`a` from values greater than :math:`a` (:math:`x > a`):

  .. math::

     \lim_{x \to a^+} f(x) = L_+

The two-sided limit :math:`\lim_{x \to a} f(x)` exists and equals :math:`L` if and only if
both one-sided limits exist and agree: :math:`L_- = L_+ = L`.

Limit Laws and Standard Limits
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Assuming :math:`\lim_{x \to a} f(x)` and :math:`\lim_{x \to a} g(x)` exist:

1. **Constant**: :math:`\lim_{x \to a} c = c`
2. **Identity**: :math:`\lim_{x \to a} x = a`
3. **Sum / Difference**: :math:`\lim_{x \to a} [f(x) \pm g(x)] = \lim_{x \to a} f(x) \pm \lim_{x \to a} g(x)`
4. **Product**: :math:`\lim_{x \to a} [f(x)\, g(x)] = \left(\lim_{x \to a} f(x)\right)\left(\lim_{x \to a} g(x)\right)`
5. **Quotient**: :math:`\lim_{x \to a} \frac{f(x)}{g(x)} = \frac{\lim_{x \to a} f(x)}{\lim_{x \to a} g(x)}` (provided :math:`\lim_{x \to a} g(x) \ne 0`)
6. **Power / Root**: :math:`\lim_{x \to a} [f(x)]^n = \left[\lim_{x \to a} f(x)\right]^n` and :math:`\lim_{x \to a} \sqrt[n]{f(x)} = \sqrt[n]{\lim_{x \to a} f(x)}` (for positive integer :math:`n`, with :math:`\lim f(x) \ge 0` when :math:`n` is even)

Common indeterminate-form limits used in engineering analysis:

.. math::

   \lim_{x \to 0} \frac{\sin x}{x} = 1, \quad
   \lim_{x \to 0} \frac{\tan x}{x} = 1, \quad
   \lim_{x \to 0} \frac{\sin ax}{x} = a, \quad
   \lim_{x \to 0} \frac{1 - \cos x}{x^2} = \frac{1}{2}

Continuity and Types of Discontinuity
-------------------------------------

A function :math:`f(x)` is **continuous at :math:`x = a`** if and only if three conditions hold:

1. :math:`f(a)` is defined.
2. :math:`\lim_{x \to a} f(x)` exists (i.e., :math:`L_- = L_+`).
3. :math:`\lim_{x \to a} f(x) = f(a)`.

When any condition fails, :math:`f(x)` exhibits a **discontinuity** at :math:`x = a`:

.. list-table:: Classification of Discontinuities
   :header-rows: 1
   :widths: 22 40 38

   * - Discontinuity Type
     - Mathematical Condition
     - Graphical Behavior
   * - **Removable**
     - :math:`\lim_{x \to a} f(x)` exists, but :math:`f(a)` is undefined or :math:`\lim_{x \to a} f(x) \ne f(a)`
     - Smooth curve with a single open hole (and possibly a displaced point) at :math:`x = a`
   * - **Jump**
     - Both :math:`\lim_{x \to a^-} f(x)` and :math:`\lim_{x \to a^+} f(x)` exist and are finite, but :math:`L_- \ne L_+`
     - Step break where left and right branches approach different heights
   * - **Infinite**
     - :math:`\lim_{x \to a^-} f(x) = \pm\infty` or :math:`\lim_{x \to a^+} f(x) = \pm\infty`
     - Vertical asymptote at :math:`x = a` where values grow unbounded

Differentiability and Derivative Rules
--------------------------------------

.. figure:: assets/differentiability-and-derivative-rules.svg
   :alt: Secant-to-tangent geometric limit defining f'(a), non-differentiable sharp corner in f(x) = |x|, and standard differentiation rules.
   :align: center
   :width: 100%
   :class: topic-infographic

   Geometric derivative definition via secant limit, continuity vs. differentiability, and core rules.

A function :math:`f(x)` is **differentiable at :math:`x = a`** if the limit of the difference quotient
exists and is finite:

.. math::

   f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h}

Geometrically, :math:`f'(a)` is the slope of the tangent line to :math:`y = f(x)` at :math:`(a, f(a))`,
obtained as the secant step :math:`h \to 0`.

Continuity vs. Differentiability
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

- **Differentiability implies continuity**: If :math:`f(x)` is differentiable at :math:`x = a`, then
  :math:`f(x)` is necessarily continuous at :math:`x = a`.
- **The converse is false**: A function can be continuous at :math:`x = a` without being differentiable
  there—for example, :math:`f(x) = |x|` is continuous at :math:`x = 0`, but its left-hand slope
  (:math:`-1`) and right-hand slope (:math:`+1`) disagree at the sharp corner.

Standard Differentiation Rules
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

1. **Constant**: :math:`\frac{d}{dx}(c) = 0`
2. **Identity**: :math:`\frac{d}{dx}(x) = 1`
3. **Power Rule**: :math:`\frac{d}{dx}(x^n) = n x^{n-1}`
4. **Constant Multiple**: :math:`\frac{d}{dx}[c\, f(x)] = c\, f'(x)`
5. **Sum / Difference**: :math:`\frac{d}{dx}[f(x) \pm g(x)] = f'(x) \pm g'(x)`
6. **Product Rule**: :math:`\frac{d}{dx}[f(x)\, g(x)] = f'(x) g(x) + f(x) g'(x)`
7. **Quotient Rule**: :math:`\frac{d}{dx}\left(\frac{f(x)}{g(x)}\right) = \frac{f'(x) g(x) - f(x) g'(x)}{[g(x)]^2}` (:math:`g(x) \ne 0`)
8. **Chain Rule**: :math:`\frac{d}{dx}[f(g(x))] = f'(g(x))\, g'(x)`

Related Topics
--------------

- For first-order and higher-order ordinary differential equations, see :doc:`differential_equations`.
- For operational calculus and derivative transforms in the :math:`s`-domain, see :doc:`laplace_transforms`.
- For linear operators, gradients, and matrix calculus foundations, see :doc:`linear_algebra`.
