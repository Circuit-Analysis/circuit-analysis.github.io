---
jupytext:
  formats: ipynb,md:myst
  text_representation:
    extension: .md
    format_name: myst
    format_version: 0.13
    jupytext_version: 1.14.1
kernelspec:
  display_name: Python 3 (ipykernel)
  language: python
  name: python3
---

(content:chapter:phasors)=

# Alternating Current: Phasors

```{code-cell} ipython3
:tags: [remove-input, remove-output]
:load: includes/python_imports.py
```

```{code-cell} ipython3
:tags: [remove-input, remove-output]

# Helper functions for the number line and complex plane figures in this chapter.
import numpy as np
from matplotlib import pyplot as plt

BLUE, RED, ORANGE = '#2a78d6', '#c4262e', '#eb8a1a'


def polar(r, degrees):
    """The complex number with magnitude r and angle in degrees."""
    return r*np.exp(1j*np.radians(degrees))


def draw_vector(ax, start, end, color):
    ax.annotate('', xy=(end.real, end.imag), xytext=(start.real, start.imag),
                arrowprops=dict(arrowstyle='-|>', color=color, linewidth=2.5,
                                mutation_scale=18, shrinkA=0, shrinkB=0))


def number_line(file, vectors, limits=(-7, 7)):
    """Each vector is (start, end, color, label, height above the line)."""
    fig, ax = plt.subplots(figsize=(9, 1.6))
    ax.annotate('', xy=(limits[1] + 0.6, 0), xytext=(limits[0] - 0.6, 0),
                arrowprops=dict(arrowstyle='<|-|>', color='k', linewidth=1))
    for n in range(limits[0], limits[1] + 1):
        ax.plot([n, n], [-0.12, 0.12], color='k', linewidth=1)
        ax.text(n, -0.25, f'${n}$', ha='center', va='top', fontsize=14)
    for start, end, color, label, height in vectors:
        draw_vector(ax, complex(start, height), complex(end, height), color)
        ax.plot(end, 0, 'o', color=color, markersize=7)
        ax.text((start + end)/2, height + 0.12, label, ha='center', va='bottom', fontsize=15)
    ax.set_xlim(limits[0] - 0.7, limits[1] + 0.7)
    ax.set_ylim(-0.9, 2)
    ax.axis('off')
    fig.savefig(file, bbox_inches='tight')
    plt.close(fig)


def complex_plane(file, vectors, limits, angles=(), points=()):
    """Each vector is (start, end, color, label, place). The place is the side of the vector
    for its label (1 or -1), or the (x, y) position of the left end of the label.
    Each angle is (start, end, radius, label), in degrees. Each point is (value, label)."""
    left, right, bottom, top = limits
    fig, ax = plt.subplots(figsize=(6, 6*(top - bottom)/(right - left)))
    ax.set_xticks(range(left, right + 1))
    ax.set_yticks(range(bottom, top + 1))
    ax.grid(color='0.88', linewidth=0.8)
    ax.axhline(0, color='k', linewidth=1)
    ax.axvline(0, color='k', linewidth=1)
    size = (right - left)/10
    box = dict(facecolor='white', edgecolor='none', pad=1)
    for start, end, color, label, place in vectors:
        start, end = complex(start), complex(end)
        draw_vector(ax, start, end, color)
        if isinstance(place, tuple):
            ax.text(*place, label, fontsize=16, bbox=box, ha='left', va='center')
            continue
        normal = 1j*(end - start)/abs(end - start)*place
        at = (start + end)/2 + 0.25*size*normal
        ax.text(at.real, at.imag, label, fontsize=16, bbox=box,
                ha='center' if abs(normal.real) < 0.3 else ('left' if normal.real > 0 else 'right'),
                va='center' if abs(normal.imag) < 0.3 else ('bottom' if normal.imag > 0 else 'top'))
    for start, end, radius, label in angles:
        arc = polar(radius, np.linspace(start, end, 100))
        ax.plot(arc.real, arc.imag, color='k', linewidth=1.2)
        at = polar(radius + 0.2*size, (start + end)/2)
        ax.text(at.real, at.imag, label, fontsize=16, bbox=box,
                ha='center' if abs(at.real) < 0.01 else ('left' if at.real > 0 else 'right'), va='bottom' if abs(at.real) < 0.01 else 'center')
    for value, label in points:
        value = complex(value)
        ax.plot(value.real, value.imag, 'ko', markersize=9)
        ax.text(value.real + 0.25*size, value.imag + 0.25*size, label, fontsize=16)
    ax.set_xlim(left, right)
    ax.set_ylim(bottom, top)
    ax.set_aspect('equal')
    ax.set_xlabel('Real', fontsize=15)
    ax.set_ylabel('Imaginary', fontsize=15)
    ax.tick_params(labelsize=13)
    fig.savefig(file, bbox_inches='tight')
    plt.close(fig)


def rotating_vector(file, degrees):
    """A unit vector at an angle, next to the cosine wave traced out by its real part."""
    end = polar(1, degrees)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 5))
    circle = polar(1, np.linspace(0, 360, 200))
    ax1.plot(circle.real, circle.imag, color='0.75', linewidth=1)
    draw_vector(ax1, 0j, end, BLUE)
    ax1.plot([end.real, end.real], [0, end.imag], color='k', linestyle='--', linewidth=1)
    ax1.plot([0, end.real], [0, 0], color=RED, linewidth=5, alpha=0.6)
    at = polar(1.25, degrees)
    ax1.text(at.real, at.imag, rf'${degrees}^\circ$', fontsize=16, ha='center', va='center',
             bbox=dict(facecolor='white', edgecolor='none', pad=1))
    ax1.set_xlim(-1.5, 1.5)
    ax1.set_xticks([-1, 0, 1])
    ax1.set_yticks([-1, 0, 1], ['$-j$', '$0$', '$j$'])
    ax1.set_aspect('equal')
    ax1.set_xlabel('Real', fontsize=15)
    ax1.set_ylabel('Imaginary', fontsize=15)
    angle = np.linspace(0, degrees, 400)
    ax2.plot(angle, np.cos(np.radians(angle)), color=BLUE, linewidth=2.5)
    ax2.plot([degrees, degrees], [0, end.real], color=RED, linewidth=5, alpha=0.6)
    ax2.plot(degrees, end.real, 'o', color=BLUE, markersize=9, clip_on=False)
    value = round(end.real, 3) + 0.0
    ax2.text(degrees + (15 if degrees < 360 else -15), end.real + (0.12 if end.real > -0.1 else -0.12),
             f'${value:g}$', fontsize=16, va='center', ha='left' if degrees < 360 else 'right')
    ax2.set_xlim(0, 370)
    ax2.set_xticks(range(0, 361, 90), [rf'${n}^\circ$' for n in range(0, 361, 90)])
    ax2.set_yticks([-1, 0, 1])
    ax2.set_xlabel('Angle', fontsize=15)
    ax2.set_ylabel('$v$', fontsize=16, rotation=0)
    for ax in (ax1, ax2):
        ax.set_ylim(-1.5, 1.5)
        ax.grid(color='0.88', linewidth=0.8)
        ax.axhline(0, color='k', linewidth=1)
        ax.tick_params(labelsize=13)
    ax1.axvline(0, color='k', linewidth=1)
    fig.savefig(file, bbox_inches='tight')
    plt.close(fig)
```

```{index} Phasors

```

## Sinusoidal Functions as Rotating Vectors

The voltages and currents in an AC circuit are sinusoidal: they follow the shape of a sine or cosine wave. Working with these functions directly means using calculus and trigonometric identities. There is an easier way, and it starts with a different picture of a sinusoid.

Imagine a vector with one end fixed at the origin, rotating counter-clockwise at a constant speed. The animation below plots the height of its tip as it rotates. The result is a sine wave.

```{figure} ./animations/media/videos/scene/480p15/SineCurveUnitCircle.gif
---
height: 450px
name: SineCurveUnitCircle
---
Converting from a rotating vector to a sine wave.
```

```{index} Sinusoid

```

The height of the tip is measured along the vertical, or imaginary, axis. We could just as well follow the tip along the horizontal, or real, axis. We will do that from here on. Don't worry about the names of the axes yet, they are explained in the next section.

The figures below stop the vector at six angles. On the left is the vector, which has a length of 1. Its horizontal part is marked in red. On the right, the horizontal part is plotted against the angle.

At $0^\circ$ the vector points along the real axis, so its horizontal part is the full length of the vector.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

rotating_vector('rotating-vector-0.svg', 0)
```

```{figure} rotating-vector-0.svg
---
height: 300px
name: rotating-vector-0
---
```

As the vector rotates, the horizontal part shrinks. At $45^\circ$ it is $\cos 45^\circ=0.707$.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

rotating_vector('rotating-vector-45.svg', 45)
```

```{figure} rotating-vector-45.svg
---
height: 300px
name: rotating-vector-45
---
```

At $90^\circ$ the vector points straight up and has no horizontal part.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

rotating_vector('rotating-vector-90.svg', 90)
```

```{figure} rotating-vector-90.svg
---
height: 300px
name: rotating-vector-90
---
```

At $180^\circ$ the vector points in the opposite direction from where it started, so the horizontal part is $-1$.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

rotating_vector('rotating-vector-180.svg', 180)
```

```{figure} rotating-vector-180.svg
---
height: 300px
name: rotating-vector-180
---
```

At $270^\circ$ the vector points straight down, and the horizontal part is zero again.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

rotating_vector('rotating-vector-270.svg', 270)
```

```{figure} rotating-vector-270.svg
---
height: 300px
name: rotating-vector-270
---
```

At $360^\circ$ the vector is back where it started and the pattern repeats.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

rotating_vector('rotating-vector-360.svg', 360)
```

```{figure} rotating-vector-360.svg
---
height: 300px
name: rotating-vector-360
---
```

The curve on the right is a cosine. The vector and the curve carry the same information, so we can use either one to describe the sinusoid.

### Describing a Sinusoid

```{index} Amplitude

```

```{index} Phase Angle

```

A sinusoidal voltage can be written as

$$ v(t)=A\cos(\omega{t}+\theta) $$

Three numbers describe it completely, and each one describes something about the rotating vector:

- The **amplitude**, $A$, is the largest value the voltage reaches. It is the length of the vector.
- The **angular frequency**, $\omega$, is how fast the vector rotates, in radians per second.
- The **phase angle**, $\theta$, is the angle of the vector at $t=0$. It tells us where the vector starts.

Two more quantities are used to describe how quickly a sinusoid repeats:

- The **period**, $T$, is the time the vector takes to complete one rotation, in seconds.
- The **frequency**, $f$, is the number of rotations completed each second, in hertz (Hz).

```{index} Frequency

```

These are related to each other and to the angular frequency. Since one rotation is $2\pi$ radians

$$ f=\frac{1}{T} $$

and

$$ \omega=2\pi{f}=\frac{2\pi}{T} $$

`````{admonition} Example
Find the amplitude, angular frequency, phase angle, frequency and period of

$$ v(t)=4\cos(10000t+45^\circ)~\text{V} $$

````{admonition} Solution
:class: tip, dropdown
The first three can be read directly from the function: $A=4~\text{V}$, $\omega=10000~\text{rad/s}$ and $\theta=45^\circ$.

The frequency is

$$ f=\frac{\omega}{2\pi}=\frac{10000~\text{rad/s}}{2\pi}=1592~\text{Hz} $$

and the period is

$$ T=\frac{1}{f}=\frac{1}{1592~\text{Hz}}=0.628~\text{ms} $$
````

`````

Be careful with the units in this function. The phase angle is usually given in degrees, but $\omega{t}$ is in radians. Convert one of them before you add the two together.

### Converting Between Sine and Cosine

A sine and a cosine have the same shape. The only difference is where they start: the sine reaches its peak $90^\circ$ after the cosine does.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

angle = np.linspace(0, 360, 400)
fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(angle, np.cos(np.radians(angle)), color=BLUE, linewidth=2.5, label=r'$\cos(\omega t)$')
ax.plot(angle, np.sin(np.radians(angle)), color=RED, linewidth=2.5, linestyle='--',
        label=r'$\sin(\omega t)=\cos(\omega t-90^\circ)$')
ax.annotate('', xy=(90, 1.12), xytext=(0, 1.12), arrowprops=dict(arrowstyle='<->', color='k'))
ax.text(45, 1.17, r'$90^\circ$', ha='center', va='bottom', fontsize=15)
ax.axhline(0, color='k', linewidth=1)
ax.grid(color='0.88', linewidth=0.8)
ax.set_xlim(0, 360)
ax.set_ylim(-1.2, 1.5)
ax.set_xticks(range(0, 361, 90), [rf'${n}^\circ$' for n in range(0, 361, 90)])
ax.set_yticks([-1, 0, 1])
ax.set_xlabel(r'$\omega t$', fontsize=15)
ax.tick_params(labelsize=13)
ax.legend(fontsize=14, loc='upper right', bbox_to_anchor=(0.89, 1))
fig.savefig('sine-cosine-shift.svg', bbox_inches='tight')
plt.close(fig)
```

```{figure} sine-cosine-shift.svg
---
height: 300px
name: sine-cosine-shift
---
```

We can convert a sine to a cosine by subtracting $90^\circ$ from its phase angle

$$ \sin(\omega{t}+\theta)=\cos(\omega{t}+\theta-90^\circ) $$

In this book we always write a sinusoid as a cosine before turning it into a vector.

### Phasors

When every source in a circuit operates at the same frequency, all of the voltages and currents share that frequency too. All of the vectors rotate at the same speed, so the angles between them never change. The rotation tells us nothing new. We can stop the vectors at $t=0$ and keep only the two numbers that are different for each one: the amplitude and the phase angle.

The stopped vector is called a **phasor**. We write it as the amplitude followed by the phase angle

$$ A\cos(\omega{t}+\theta)\quad\rightarrow\quad A\angle\theta $$

For example, $4\cos(10000t+45^\circ)~\text{V}$ becomes $4\angle{45^\circ}~\text{V}$. A sine is converted to a cosine first, so $4\sin(10000t+45^\circ)~\text{V}$ becomes $4\angle{-45^\circ}~\text{V}$.

To go back to a function of time, use the amplitude and phase angle in a cosine. The frequency is not part of the phasor, so we have to remember it.

Phasors are vectors on a 2D plane. To use them we need to be able to add, subtract, multiply and divide them, and complex numbers let us do exactly that.

## Review of Complex Numbers

%The horrible ways complex numbers are taught
%complex numbers: an extension of the 1D number line into the 2D complex plane
The first thing you learned about numbers was how to count: 1,2,3,4,... Then you learned what 0 was and then that there are numbers less than zero: -1,-2,-3,-4,... All of these numbers allow you to locate points on a number line. The numbers indicate two things:

- How many "steps" or units away from the origin, indicated by the magnitude of the number
- The direction away from the origin, indicated by the sign of the number

For instance, the number +2 locates a point on a 1D number line that is 2 units to the right of the origin

```{code-cell} ipython3
:tags: [remove-input, remove-output]

number_line('number-line-positive.svg', [(0, 2, BLUE, '$+2$', 0.5)])
```

```{figure} number-line-positive.svg
---
height: 120px
name: number-line-positive
---
```

and the number -3 locates a point that is three units to the left of the origin

```{code-cell} ipython3
:tags: [remove-input, remove-output]

number_line('number-line-negative.svg', [(0, -3, RED, '$-3$', 0.5)])
```

```{figure} number-line-negative.svg
---
height: 120px
name: number-line-negative
---
```

These numbers are often referred to as scalars.

A complex, or "imaginary", number accomplishes the same thing as a scalar number. It locates a point in space by giving an indication of the distance from the origin, and the direction away from the origin. However, there is a difference. A scalar locates a point on 1D line and a complex number locates a point on a 2D plane.

For example, the number +2 can be expressed as a complex number by indicating the distance from the origin and direction in a type of complex number called a polar number. The scalar +2 is equal to $2\angle 0^\circ$ in polar form.  The value before the angle symbol indicates the distance from the origin and the angle indicates the direction away from the positive real axis.  A positive angle is measured in the counter-clockwise direction.  $2\angle 0^\circ$ is shown on the complex plane below in blue.  -3 can be represented in polar form as $3\angle 180^\circ$ and is shown in red.

The real advantage of complex numbers is the ability to locate numbers that are not on the real number line. For instance, to locate a point 4 units from the origin in the 125$^\circ$ direction we can draw $4\angle 125^\circ$ in orange.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('complex-plane-polar-examples.svg',
              [(0, 2, BLUE, r'$2\angle 0^\circ$', -1),
               (0, -3, RED, r'$3\angle 180^\circ$', 1),
               (0, polar(4, 125), ORANGE, r'$4\angle 125^\circ$', 1)],
              (-5, 5, -2, 5))
```

```{figure} complex-plane-polar-examples.svg
---
height: 300px
name: complex-plane-polar-examples
---
```

In all instances we are locating a point with a distance from the origin and a direction. This is consistent whether we are locating the point on a number line or the 2D complex plane.

### Other Complex Number Forms

The form we have been using so far in this section is known as polar form. There are two other commonly used forms for complex numbers. In all cases the complex number represents a point on the complex plane. So let's pick a point on a plane:

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('complex-plane-point.svg',
              [],
              (-1, 6, -1, 5), points=[(4+3j, '')])
```

```{figure} complex-plane-point.svg
---
height: 300px
name: complex-plane-point
---
```

We can represent the location of the black dot shown on the plane above in three forms.

### Polar Form

This is the form introduced earlier in this section. It specifies a direction and distance from the origin to the point.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('complex-plane-polar-form.svg',
              [(0, 4+3j, BLUE, '$5$', 1)],
              (-1, 6, -1, 5), angles=[(0, 36.86, 1.5, r'$36.86^\circ$')],
              points=[(4+3j, r'$5\angle 36.86^\circ$')])
```

```{figure} complex-plane-polar-form.svg
---
height: 300px
name: complex-plane-polar-form
---
```

### Rectangular Form

We can use the rectangular form to represent the same point. This form specifies a distance from the origin along the real (horizontal) axis and a distance from the real axis parallel to the imaginary (vertical) axis.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('complex-plane-rectangular-form.svg',
              [(0, 4+3j, BLUE, '', 1),
               (0, 4, RED, '$4$', -1),
               (4, 4+3j, ORANGE, '$j3$', -1)],
              (-1, 6, -1, 5), points=[(4+3j, '$4+j3$')])
```

```{figure} complex-plane-rectangular-form.svg
---
height: 300px
name: complex-plane-rectangular-form
---
```

The same type of information is included in this form: direction and distance. Direction is taken from the real and imaginary axes and distance is specified as scalar values. Ultimately we use this new form to locate the same point on the complex plane. Therefore we can correctly state that

$$
5\angle 36.86^\circ=4+j3
$$

The complex numbers look different but they locate the same point on the plane.

### Exponential Form

The last form we will discuss is the exponential form. This form shares the same information as polar but in a different format. The format change can be explained by a Swiss mathematician named Euler. I'll restate his identity here. I encourage you to read more about his work if you are interested but will not require you to understand the details of the identity.

$$
e^{j\theta}=\cos\theta+j\sin\theta
$$

A coefficient is commonly included when using this form and can be distributed to the other terms

$$
Ae^{j\theta}=A\cos\theta+jA\sin\theta
$$

Euler specified the angle of the complex value using radians rather than degrees. In the example we've been using $36.86^\circ$ is approximately $0.643$ radians. Therefore we can locate the same point on the plane shown below

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('complex-plane-exponential-form.svg',
              [(0, 4+3j, BLUE, '$5$', 1)],
              (-1, 6, -1, 5), angles=[(0, 36.86, 1.5, r'$0.643~\mathrm{rad}$')],
              points=[(4+3j, '$5e^{j0.643}$')])
```

```{figure} complex-plane-exponential-form.svg
---
height: 300px
name: complex-plane-exponential-form
---
```

Notice that the information contained within the exponential form $5e^{j0.643}$ contains a distance from the origin and an angle just as in the polar form. We can correctly state that

$$
5\angle 36.86^\circ=5e^{j0.643}
$$

While the identity originally specified the angle in radians modern calculators sometimes can specify the angle in degrees. So we may also see the exponential form written as

$$
5e^{j36.86^\circ}
$$

### Conversion Between Complex Forms

Since all of the complex forms introduced above can specify the same point it is possible to convert any complex form to any of the others. If we reexamine the complex planes in this section it should become clear that the vectors of the different forms create a right triangle. Therefore, conversion between the types is an application of trigonometry and Pythagoras' theorem.

### Polar/Exponential to Rectangular

If a polar value is given as

$$ A\angle\theta $$

conversion to exponential form is as simple as writing

$$ Ae^{j\theta} $$

respecting the units of the angle $\theta$.
Either of those two forms can be converted to the rectangular form

$$ a+jb $$

using trigonometry to state

$$ a=A\cos\theta $$

and

$$ b=A\sin\theta $$

again respecting the units of $\theta$. (Check your calculator mode!)

### Rectangular to Polar/Exponential

If a rectangular value is given as

$$ a+jb $$

it can be converted to either the polar or exponential forms

$$ A\angle\theta=Ae^{j\theta} $$

using trigonometry and the Pythagorean theorem to state

$$ A=\sqrt{a^2+b^2} $$

and

$$ \theta=\tan^{-1}\frac{b}{a} $$

once more, respecting the units of $\theta$. (Check your calculator mode again... just to be sure!) You must also consider that the angle $\theta$ is measured from the real axis in the counter-clockwise direction. If the complex number is in the second or third quadrant (that is, if $a$ is negative) you must add $180^\circ$ (or $\pi$ radians) to the angle your calculator gives before writing the converted complex value.
%TODO perhaps an illustrative example of this here.

### Extending Operations into 2D Plane

%Reconsidering 1D operations and extension to 2D
Now that we can locate points on a 2D plane instead of a simple 1D number line we should reconsider the operations we perform on these new numbers. What we will find is that the operations are the same regardless of the type of number we are using. Stated differently, the scalar operations reviewed below are equivalent to complex operations on a 2D plane.

Different operations are easier in different complex forms. When performing operations by hand I suggest converting the number to the following forms:

```{list-table} Operations and form of complex numbers.
:name: table-operations
:header-rows: 1

* - Rectangular
  - Polar or Exponential
* - Addition
  - Multiplication
* - Subtraction
  - Division
* - Negation
  - Negation
* -
  - Inversion
```

### Addition

With operations we can begin to visualize and represent more realistic problems. Since we're relearning how to add let's revisit some problems you may have heard when you were learning addition the first time such as

> _Colin walks 2 meters in one direction. Now he walks 3 meters in the same direction. How far is Colin from where he started?_

or

> _Lauren has 2 apples and Anna gave her 3 apples. How many apples does Lauren have?_

These problems are simplistic but allow us to illustrate the familiar operations we learned early in life. The problems also hint at the fact that these numbers represent something; physical distance in the first example and number of apples in the second. This seems natural to us when using scalar numbers. The same is true with complex numbers: the numbers still mean something and should have an appropriate unit assigned. Complex numbers can represent physical distance in the same way as scalars just with another dimension. Complex numbers can also represent voltage, current, force, torque, apples, etc.

Let's consider the first problem by showing the implied addition operation on a number line. The first move to the right can be represented by +2 and the second can be represented by +3. To add them together (2+3=5) on the number line we draw both vectors placing them "tip-to-tail".

```{code-cell} ipython3
:tags: [remove-input, remove-output]

number_line('addition-number-line.svg', [(0, 2, BLUE, '2 m', 0.5), (2, 5, RED, '3 m', 0.5)])
```

```{figure} addition-number-line.svg
---
height: 120px
name: addition-number-line
---
```

The result of the operation is the location that the combination points to, in this case +5.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

number_line('addition-number-line-result.svg', [(0, 5, ORANGE, '5 m', 0.5)])
```

```{figure} addition-number-line-result.svg
---
height: 120px
name: addition-number-line-result
---
```

If we must express these quantities as complex numbers the imaginary components will be zero indicating that the numbers are on the real axis. The operation can be described as

```{list-table} Addition of complex numbers with zero imaginary component.
:name: table-complex-addition
:header-rows: 0

* -
  - 2+j0
* - $+$
  - 3+j0
* -
  - **5+j0**
```

The result, $5+j0$, can be rewritten as simply 5 since $0\times j=0$

We can take the same approach in the complex plane. Given two rectangular complex numbers, say $4+j3$ and $-2+j1$, we can add them together by placing them tip-to-tail on the complex plane.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('addition-complex-plane.svg',
              [(0, 4+3j, BLUE, '$4+j3$', -1),
               (4+3j, 2+4j, RED, '$-2+j1$', -1),
               (0, 2+4j, ORANGE, '$2+j4$', 1)],
              (-2, 6, -1, 6))
```

```{figure} addition-complex-plane.svg
---
height: 300px
name: addition-complex-plane
---
```

The result is shown in orange on the plane and is equal to a vector with value 2+j4. We can arrive at this result mathematically rather than relying on the picture. In this case the real components add separately from the imaginary components.

```{list-table} Addition of complex numbers.
:name: table-complex-addition-non-zero
:header-rows: 0

* -
  - 4+j3
* - $+$
  - -2+j1
* -
  - **2+j4**
```

This operation is straight-forward if the complex values are in rectangular form. That is less true if they are in polar or exponential form. The plot above does not change but the calculation is less clear

```{list-table} Addition of complex numbers.
:name: table-complex-operations
:header-rows: 0

* -
  - $5\angle 36.86^\circ$
* - $+$
  - $2.236\angle 153.43^\circ$
* -
  - $4.472\angle 63.43^\circ$
```

This is why I prefer rectangular form for addition.

### Negation

A scalar value has the same two pieces of information as a polar number. The distance from the origin is clearly the magnitude (absolute value) of the number. The direction may not be immediately obvious. The sign of the scalar number tells us whether it is located to the left or right of the origin.

When we negate a number (multiply by -1) we simply switch the side of the origin the number is located on. The distance from the origin remains the same.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

number_line('negation-number-line.svg', [(0, 2, BLUE, '$2$', 0.5), (0, -2, RED, '$-2$', 0.5)])
```

```{figure} negation-number-line.svg
---
height: 120px
name: negation-number-line
---
```

We can also consider these numbers in polar form. We are constrained to the real numbers for now. The negative sign can be replaced with the angle as we would if the numbers were not constrained to the real axis.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

number_line('negation-number-line-polar.svg', [(0, 2, BLUE, r'$2\angle 0^\circ$', 0.5), (0, -2, RED, r'$2\angle 180^\circ$', 0.5)])
```

```{figure} negation-number-line-polar.svg
---
height: 120px
name: negation-number-line-polar
---
```

So $-2\angle 0^\circ$ is equivalent to $2\angle 180^\circ$ and $-2\angle 180^\circ$ is equivalent to $2\angle 0^\circ$. This rotation by $180^\circ$ extends to the complex plane. Negating $5\angle 36.86^\circ$ is shown graphically here resulting in $5\angle 216.86^\circ$

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('negation-complex-plane-polar.svg',
              [(0, polar(5, 36.86), BLUE, r'$5\angle 36.86^\circ$', (1.9, 0.9)),
               (0, polar(5, 216.86), RED, r'$5\angle 216.86^\circ$', (-1.9, -2.2))],
              (-5, 5, -4, 4), angles=[(0, 216.86, 1.3, r'$216.86^\circ$')])
```

```{figure} negation-complex-plane-polar.svg
---
height: 300px
name: negation-complex-plane-polar
---
```

Mathematically we can find the negative of a complex number in either form. In polar form, we rotate by $180^\circ$ modulo 360 (never exceeding a magnitude of the angle of $360^\circ$). So

$$ -5\angle 36.86^\circ=5\angle(36.86^\circ+180^\circ)=5\angle 216.86^\circ $$

or

$$ -5\angle 36.86^\circ=5\angle(36.86^\circ-180^\circ)=5\angle -143.14^\circ $$

The same thing can be accomplished in rectangular form. Since

$$ 5\angle 36.86^\circ=4+j3 $$

we can consider

$$ -(4+j3) $$

I included the parentheses deliberately to emphasize that the negative sign will distribute to both terms. Therefore,

$$ -(4+j3)=-4-j3 $$

Which we can see graphically as

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('negation-complex-plane.svg',
              [(0, 4+3j, BLUE, '$4+j3$', -1),
               (0, -4-3j, RED, '$-4-j3$', -1)],
              (-5, 5, -4, 4))
```

```{figure} negation-complex-plane.svg
---
height: 300px
name: negation-complex-plane
---
```

We can also see graphically that the negation of the rectangular form matches the negation of the polar form. So

$$ -4-j3=5\angle 216.86^\circ $$

### Subtraction

Subtraction is a simple combination of negation and addition. For instance to perform

```{list-table} Subtraction of complex numbers.
:name: table-complex-subtraction
:header-rows: 0

* -
  - 1+j4
* - $-$
  - 3+j2
* -
  - -2+j2
```

Recall that the negative sign distributes to both terms before an addition is performed.

```{list-table} Subtraction distributes.
:name: table-complex-subtraction-distributes
:header-rows: 0

* -
  - 1+j4
* - $+$
  - -3-j2
* -
  - -2+j2
```

Negate the second term, add it to the first. Let's consider this subtraction graphically.

Start with the second term, $3+j2$ in this case.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('subtraction-second-operand.svg',
              [(0, 3+2j, RED, '$3+j2$', 1)],
              (-4, 4, -3, 4))
```

```{figure} subtraction-second-operand.svg
---
height: 300px
name: subtraction-second-operand
---
```

Next, negate it.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('subtraction-negate.svg',
              [(0, -3-2j, RED, '$-3-j2$', -1)],
              (-4, 4, -3, 4))
```

```{figure} subtraction-negate.svg
---
height: 300px
name: subtraction-negate
---
```

Finally, add the first operand, $1+j4$ in this case, by placing the vectors tip-to-tail.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('subtraction-result.svg',
              [(0, -3-2j, RED, '$-3-j2$', 1),
               (-3-2j, -2+2j, BLUE, '$1+j4$', (-4.3, 0.5)),
               (0, -2+2j, ORANGE, '$-2+j2$', -1)],
              (-5, 4, -3, 4))
```

```{figure} subtraction-result.svg
---
height: 300px
name: subtraction-result
---
```

The result is shown in orange on the previous plot, $-2+j2$.

### Multiplication

Multiplication stretches and rotates a value. This is true whether you are multiplying two scalar numbers or two complex numbers. When multiplying two numbers the result can be found using

$$
(r_1\angle\theta_1)(r_2\angle\theta_2)=r_1r_2\angle(\theta_1+\theta_2)
$$

One magnitude is stretched by the other. One angle is rotated by the other.

Let's multiply two scalars. You were likely taught that a negative times a positive is a negative and a negative times a negative is a positive. This works fine for a single dimension but it is more general if restated as a stretch and a rotate. 2 times -3 can be shown on the number line though the vectors have been labeled in polar form.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

number_line('multiplication-positive-negative.svg', [(0, 2, BLUE, r'$2\angle 0^\circ$', 0.5), (0, -3, RED, r'$3\angle 180^\circ$', 0.5)])
```

```{figure} multiplication-positive-negative.svg
---
height: 120px
name: multiplication-positive-negative
---
```

$2\angle 0^\circ$ is stretched to 3 times its length and rotated by $180^\circ$. The result is $6\angle 180^\circ$ also known as -6.

$$ (2\times 3)\angle (0^\circ +180^\circ)=6\angle 180^\circ=-6 $$

```{code-cell} ipython3
:tags: [remove-input, remove-output]

number_line('multiplication-positive-negative-result.svg', [(0, -6, ORANGE, r'$6\angle 180^\circ=-6$', 0.5)])
```

```{figure} multiplication-positive-negative-result.svg
---
height: 120px
name: multiplication-positive-negative-result
---
```

This result is consistent with the "negative times a positive is a negative" adage you were taught in grade school.

We can examine another case, -2 times -3, shown on the number line below with the value expressed as polar numbers.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

number_line('multiplication-negative-negative.svg', [(0, -2, BLUE, r'$2\angle 180^\circ$', 0.4), (0, -3, RED, r'$3\angle 180^\circ$', 1.3)])
```

```{figure} multiplication-negative-negative.svg
---
height: 120px
name: multiplication-negative-negative
---
```

$2\angle 180^\circ$ is stretched to 3 times its length and rotated by $180^\circ$. The result is $6\angle 360^\circ$ which can be written as $6\angle 0^\circ$ also known as +6.

$$ (2\times 3)\angle (180^\circ +180^\circ)=6\angle 360^\circ=6\angle 0^\circ=+6 $$

```{code-cell} ipython3
:tags: [remove-input, remove-output]

number_line('multiplication-negative-negative-result.svg', [(0, 6, ORANGE, r'$6\angle 0^\circ=+6$', 0.5)])
```

```{figure} multiplication-negative-negative-result.svg
---
height: 120px
name: multiplication-negative-negative-result
---
```

This result is consistent with the "negative times a negative is a positive" adage you were taught in grade school. So in polar form multiplication looks consistent with what you already know about multiplication of 1D values. The benefit of restating multiplication as stretching and rotating comes from extending it onto the 2D complex plane.

If we consider the example

$$ (2\angle 125^\circ)(3\angle -45^\circ) $$

the result can be found by performing

$$ (2\times3)\angle(125^\circ+(-45^\circ))=6\angle 80^\circ $$

Graphically the two operands and the product are shown here

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('multiplication-complex-plane.svg',
              [(0, polar(2, 125), BLUE, r'$2\angle 125^\circ$', 1),
               (0, polar(3, -45), RED, r'$3\angle -45^\circ$', 1),
               (0, polar(6, 80), ORANGE, r'$6\angle 80^\circ$', -1)],
              (-4, 4, -3, 7))
```

```{figure} multiplication-complex-plane.svg
---
height: 300px
name: multiplication-complex-plane
---
```

### Inverse

When a number is multiplied by its inverse the result is real valued 1 also known as $1\angle 0^\circ$. With scalars, the inverse of 2 is $\frac{1}{2}$. Multiplying the two values results in

$$ \frac{2}{1}\times\frac{1}{2}=\frac{2}{2}=1=1\angle 0^\circ $$

Graphically, the two vectors shown here

```{code-cell} ipython3
:tags: [remove-input, remove-output]

number_line('inverse-number-line.svg', [(0, 2, BLUE, '$2$', 1.2), (0, 0.5, RED, r'$\frac{1}{2}$', 0.3)], limits=(-3, 3))
```

```{figure} inverse-number-line.svg
---
height: 120px
name: inverse-number-line
---
```

results in

```{code-cell} ipython3
:tags: [remove-input, remove-output]

number_line('inverse-number-line-result.svg', [(0, 1, ORANGE, '$1$', 0.5)], limits=(-3, 3))
```

```{figure} inverse-number-line-result.svg
---
height: 120px
name: inverse-number-line-result
---
```

when multiplied together.

We can find the inverse of the polar number $r\angle\theta$ by asking 1) what magnitude will result in 1 when multiplied with $r$ and 2) what angle will result in $0^\circ$ when added to $\theta$? The answer to both questions is

$$ \frac{1}{r\angle\theta}=(r\angle\theta)^{-1}=\frac{1}{r}\angle{-\theta} $$

The multiplication of the value and its inverse can be expressed as

$$ {2\angle25^\circ}\times(2\angle25^\circ)^{-1}=(2\times\frac{1}{2})\angle(25^\circ+(-25^\circ))=1\angle 0^\circ=1 $$

Graphically, $2\angle25^\circ$, its inverse, and the result of the multiplication are all shown here

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('inverse-complex-plane.svg',
              [(0, polar(2, 25), BLUE, r'$2\angle 25^\circ$', 1),
               (0, polar(1/2, -25), RED, r'$\frac{1}{2}\angle -25^\circ$', (0.5, -0.35)),
               (0, 1, ORANGE, r'$1\angle 0^\circ$', (1.08, -0.15))],
              (-1, 3, -1, 2))
```

```{figure} inverse-complex-plane.svg
---
height: 300px
name: inverse-complex-plane
---
```

Once again, the operation is consistent whether performed on a 1D number line or 2D complex plane.

### Division

Division is a simple combination of inversion and multiplication. For instance to perform

$$ 6\div2=3 $$

we invert the second operand and then perform a multiplication

$$ 6\times\frac{1}{2}=3 $$

Let's perform this graphically on a complex example. First invert the second operand and then multiply it by the first. If the complex division is

$$ (6\angle75^\circ)\div(2\angle10^\circ)=(3\angle65^\circ) $$

take the second operand

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('division-second-operand.svg',
              [(0, polar(2, 10), RED, r'$2\angle 10^\circ$', 1)],
              (-1, 5, -1, 6))
```

```{figure} division-second-operand.svg
---
height: 300px
name: division-second-operand
---
```

Invert it.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('division-invert.svg',
              [(0, polar(1/2, -10), RED, r'$\frac{1}{2}\angle -10^\circ$', (0.55, -0.4))],
              (-1, 5, -1, 6))
```

```{figure} division-invert.svg
---
height: 300px
name: division-invert
---
```

Finally, multiply it by the first operand

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('division-result.svg',
              [(0, polar(6, 75), BLUE, r'$6\angle 75^\circ$', (1.45, 4.5)),
               (0, polar(1/2, -10), RED, r'$\frac{1}{2}\angle -10^\circ$', (0.55, -0.4)),
               (0, polar(3, 65), ORANGE, r'$3\angle 65^\circ$', -1)],
              (-1, 5, -1, 6))
```

```{figure} division-result.svg
---
height: 300px
name: division-result
---
```

In general, complex division is performed as

$$ (r_1\angle\theta_1)\div(r_2\angle\theta_2)=\frac{r_1}{r_2}\angle(\theta_1-\theta_2) $$

### So what's the deal with $j=\sqrt{-1}$ ?

You were undoubtedly taught the fact that the square root of a negative number does not exist and therefore it is labeled "imaginary". This is one of the greatest disservices that is done in math classrooms. Is it true that $\sqrt{-1}=j$? Yes. Is it the most important fact about imaginary (complex) numbers? No. It is a mere consequence of everything that we've discussed in this section. It is far more important that the operations performed on 1D scalar numbers are the same as the operations performed on 2D complex numbers. This is what should be taught. This should be the one thing most students remember about complex numbers. But it is not.

I said it was true so I will briefly demonstrate that using the operations and complex forms discussed in this section. But please remember that it is a consequence of the important concepts, not the important concept itself.

The complex value $j$ can be plotted as

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('j-rectangular.svg',
              [(0, 1j, BLUE, '$j$', -1)],
              (-2, 2, -1, 2))
```

```{figure} j-rectangular.svg
---
height: 300px
name: j-rectangular
---
```

To locate that same point we can express it as $1\angle90^\circ$

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('j-polar.svg',
              [(0, 1j, BLUE, r'$1\angle 90^\circ$', 1)],
              (-2, 2, -1, 2), angles=[(0, 90, 0.4, r'$90^\circ$')])
```

```{figure} j-polar.svg
---
height: 300px
name: j-polar
---
```

Squaring that value we find

$$ (1\angle90^\circ)\times(1\angle90^\circ)=(1\times1)\angle(90^\circ+90^\circ)=1\angle180^\circ $$

$1\angle180^\circ$ can also be expressed as -1

```{code-cell} ipython3
:tags: [remove-input, remove-output]

complex_plane('j-squared.svg',
              [(0, -1, ORANGE, r'$1\angle 180^\circ$', 1)],
              (-2, 2, -1, 2), angles=[(0, 180, 0.4, r'$180^\circ$')])
```

```{figure} j-squared.svg
---
height: 300px
name: j-squared
---
```

Reverting back to using $j$ for $1\angle90^\circ$ and -1 for $1\angle180^\circ$ we can state that

$$ j\times j=j^2=-1 $$

and therefore

$$ \sqrt{j^2}=j=\sqrt{-1} $$

So it's true but it is better thought of as a number, an actual number since it really exists just like any other point on the complex plane. It is a vector that when multiplying some other value it leaves that magnitude unchanged and rotates the angle by positive 90 degrees.

## Impedance

I've hopefully impressed upon you that all of circuit analysis is built on the three fundamental laws: Ohm's law, KVL, and KCL. We have to revisit Ohm's law as we begin to consider the new passive circuit elements. Ohm's law relates the voltage and current across and through a resistor. We can develop a similar relationship for capacitors and inductors using complex numbers.

### Resistive Component

Let's consider a sinusoidal voltage placed across a resistor. That voltage takes the form of

$$ v(t)=A\cos(\omega{t}+\theta)~\text{V} $$

Notice that even though the voltage is a time variant function it still has the appropriate unit of volts assigned to it. The voltage source is connected to the resistor as shown here

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='ac-resistor.svg') as d:
    d += (Vs := elm.SourceSin().up().label(['-', '$v(t)$', '+'], loc='top'))
    d += elm.Line().right()
    d += (Z := elm.Resistor().down().label('$R$', loc='bottom'))
    d += elm.CurrentLabelInline(direction='in').at(Z).label('$i(t)$', loc='top')
    d += elm.Line().left().tox(Vs.start)
```

```{figure} ac-resistor.svg
---
height: 300px
name: ac-resistor
---
```

We need to find $i(t)$ using what we know about the voltage/current relationship of a resistor. Ohm's law can be stated with the two time-variant functions

$$ v(t)=i(t)R $$

and can be solved for $i(t)$ resulting in

$$ i(t)=\frac{A\cos(\omega{t}+\theta)}{R}~\text{A} $$

Once again notice that a voltage divided by a resistance results in a current with the unit amperes. This new function takes on that unit. Next we can consider the voltage/current relationship since we have functions defined for both. Dividing the voltage by the current is consistent with Ohm's law. It is a bit circular to perform when considering the resistor but we will follow the same pattern as we consider the other passive circuit elements. We can state the voltage/current relationship as

$$ \frac{v(t)}{i(t)}=\frac{A\cos(\omega{t}+\theta)~\text{V}}{\frac{A}{R}\cos(\omega{t}+\theta)~\text{A}} $$

The cosines in this case are straightforward and clearly cancel each other as one is in the numerator and one is in the denominator. However, in the interest of showing how we will approach the other passive circuit elements, and to demonstrate the approach is consistent for all elements, we will transform the cosines to phasors resulting in

$$ \frac{v(t)}{i(t)}=\frac{A}{\frac{A}{R}}\frac{(1\angle\theta)~\text{V}}{(1\angle\theta)~\text{A}} $$

Dividing the phasors results in 1. A in the numerator cancels A in the denominator and R ends up in the numerator. We give this value a new name when dealing with sinusoidal voltages and currents. The impedance is the complex relationship between voltage and current

$$ Z_R=\frac{v(t)}{i(t)}=R~\Omega $$

The impedance of a resistor is just its resistance. It may seem strange to say that $R~\Omega$ is a complex number but it does locate a point on the complex plane. It just happens that the point is on the real axis with no imaginary component. In other words it could be expressed as $R+j0~\Omega$.

### Reactive Components

We can now consider the other two passive elements using the same thought process as we did for the resistor.

(content:subsubsub:capacitor)=

#### Capacitor

Let's consider a sinusoidal voltage placed across a capacitor. That voltage again takes the form of

$$ v(t)=A\cos(\omega{t}+\theta)~\text{V} $$

The voltage source is connected to the capacitor as shown here

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='ac-capacitor.svg') as d:
    d += (Vs := elm.SourceSin().up().label(['-', '$v(t)$', '+'], loc='top'))
    d += elm.Line().right()
    d += (Z := elm.Capacitor().down().label('$C$', loc='bottom'))
    d += elm.CurrentLabelInline(direction='in').at(Z).label('$i(t)$', loc='top')
    d += elm.Line().left().tox(Vs.start)
```

```{figure} ac-capacitor.svg
---
height: 300px
name: ac-capacitor
---
```

We need to find $i(t)$ using what we know about the voltage/current relationship of a capacitor. The capacitor equation can be stated with the two time-variant functions

$$ i(t)=C\frac{dv(t)}{dt} $$

The time-derivative of the voltage is

$$ \frac{dv(t)}{dt}={-A}\omega\sin(\omega{t}+\theta) $$

Notice the $\omega$ in the coefficient results from the chain rule. This derivative can be substituted into the capacitor equation

$$ i(t)={-A}\omega{C}\sin(\omega{t}+\theta)~\text{A} $$

Next we can consider the voltage/current relationship since we have functions defined for both. Dividing the voltage by the current is consistent with the units of Ohm's law. We will follow the same pattern as we did for the resistor. We can state the voltage/current relationship as

$$ Z_C=\frac{v(t)}{i(t)}=\frac{A\cos(\omega{t}+\theta)~\text{V}}{ {-A}\omega{C}\sin(\omega{t}+\theta)~\text{A}} $$

This is where phasors prove useful. Without phasors we would have to rely on some esoteric trig identities but let's not do that here. Recall from the section introducing phasors that a sine can be converted to a cosine by shifting the phase angle by ${-90}^\circ$.

$$ Z_C=\frac{v(t)}{i(t)}=\frac{A\cos(\omega{t}+\theta)~\text{V}}{ {-A}\omega{C}\cos(\omega{t}+\theta-90^\circ)~\text{A}} $$

The cosines can now be transformed to phasors and divided

$$ Z_C=\frac{v(t)}{i(t)}=\frac{A}{ {-A}\omega{C}}\frac{(1\angle\theta)~\text{V}}{(1\angle[\theta-90^\circ])~\text{A}}=\frac{A}{ {-A}\omega{C}}(1\angle[\theta-(\theta-90^\circ)])~\Omega $$

The amplitude, $A$, of each function cancel each other. Distributing the negative sign into the angle of the denominator leaves only a $+90^\circ$

$$ Z_C=\frac{v(t)}{i(t)}=\frac{-1}{\omega{C}}(1\angle90^\circ)~\Omega $$

This result meets our definition of impedance: a complex number that relates a voltage to a current if they are both sinusoidal but it is not the form typically used. The polar form $(1\angle{90^\circ})$ is usually replaced by the rectangular form ($j$).

$$ Z_C=\frac{v(t)}{i(t)}=\frac{-j}{\omega{C}}~\Omega $$

In some instances you may find the $j$ moved to the denominator. To do this let's consider $j=1\angle{90^\circ}$ and

$$ \frac{1}{j}=\frac{1\angle{0^\circ}}{1\angle{90^\circ}}=1\angle({-90}^\circ)=-j $$

When j moves between the numerator and denominator it is negated. Therefore the impedance can be stated in two ways

$$ Z_C=\frac{-j}{\omega{C}}~\Omega=\frac{1}{j\omega{C}}~\Omega $$

These forms also match the definition of impedance, a complex number that relates sinusoidal voltages and currents for a capacitor. Notice it is purely imaginary and results in a $90^\circ$ phase shift.

(content:subsubsub:inductor)=

#### Inductor

Last one! Let's consider a sinusoidal voltage placed across an inductor. That voltage again takes the form of

$$ v(t)=A\cos(\omega{t}+\theta)~\text{V} $$

The voltage source is connected to the inductor as shown here

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='ac-inductor.svg') as d:
    d += (Vs := elm.SourceSin().up().label(['-', '$v(t)$', '+'], loc='top'))
    d += elm.Line().right()
    d += (Z := elm.Inductor().down().label('$L$', loc='bottom'))
    d += elm.CurrentLabelInline(direction='in').at(Z).label('$i(t)$', loc='top')
    d += elm.Line().left().tox(Vs.start)
```

```{figure} ac-inductor.svg
---
height: 300px
name: ac-inductor
---
```

We need to find $i(t)$ using what we know about the voltage/current relationship of an inductor. The inductor equation can be stated with the two time-variant functions

$$
i(t)=\frac{1}{L}\int v(\tau)d\tau
$$

The integral of the voltage is

$$
\int A\cos(\omega{t}+\theta)~dt=\frac{A}{\omega}\sin(\omega{t}+\theta)
$$

Notice the $\omega$ in the coefficient results from u-substitution. This integral can be substituted into the inductor equation

$$ i(t)=\frac{A}{\omega{L}}\sin(\omega{t}+\theta)~\text{A} $$

Next we can consider the voltage/current relationship since we have functions defined for both. Dividing the voltage by the current is consistent with the units of Ohm's law. We will follow the same pattern as we did for the resistor. We can state the voltage/current relationship as

$$ Z_L=\frac{v(t)}{i(t)}=\frac{A\cos(\omega{t}+\theta)~\text{V}}{\frac{A}{\omega{L}}\sin(\omega{t}+\theta)~\text{A}} $$

Again, a sine can be converted to a cosine by shifting the phase angle by ${-90}^\circ$.

$$ Z_L=\frac{v(t)}{i(t)}=\frac{A\cos(\omega{t}+\theta)~\text{V}}{\frac{A}{\omega{L}}\cos(\omega{t}+\theta-90^\circ)~\text{A}} $$

The cosines can now be transformed to phasors and divided

$$ Z_L=\frac{v(t)}{i(t)}=\frac{A}{\frac{A}{\omega{L}}}\frac{(1\angle\theta)~\text{V}}{(1\angle[\theta-90^\circ])~\text{A}}=\frac{A}{\frac{A}{\omega{L}}}(1\angle[\theta-(\theta-90^\circ)])~\Omega $$

The amplitude, $A$, of each function cancel each other and $\omega{L}$ moves to the numerator. Distributing the negative sign into the angle of the denominator leaves only a $+90^\circ$.

$$ Z_L=\frac{v(t)}{i(t)}={\omega{L}}(1\angle90^\circ)~\Omega $$

This result meets our definition of impedance: a complex number that relates a voltage to a current if they are both sinusoidal but it is not the form typically used. The polar form $(1\angle{90^\circ})$ is usually replaced by the rectangular form ($j$).

$$ Z_L=\frac{v(t)}{i(t)}=j\omega{L}~\Omega $$

Notice it is purely imaginary and results in a $90^\circ$ phase shift in the opposite direction as the capacitor.

The impedances of the three passive elements are summarized in the table below.

| Element | Resistance ($\Omega$) | Reactance ($\Omega$) | Impedance ($\Omega$) |
| :--- | :---: | :---: | :---: |
| Resistor | $R$ | $0$ | $R+j0$ |
| Inductor | $0$ | $\omega{L}$ | $0+j\omega{L}$ |
| Capacitor | $0$ | $-\frac{1}{\omega{C}}$ | $0-\frac{j}{\omega{C}}=\frac{1}{j\omega{C}}$ |

## Equivalent Impedances

### Equivalent Impedance: Series

Two elements connected in series share one node **exclusively**.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='impedance-series.svg') as d:
    d += elm.ResistorIEC().right().label('$Z_1$')
    d += elm.ResistorIEC().right().label('$Z_2$')
```

```{figure} impedance-series.svg
---
height: 120px
name: impedance-series
---
```

When two impedances are in series they can be redrawn as a single impedance

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='impedance-series-equivalent.svg') as d:
    d += elm.ResistorIEC().right().label('$Z_1+Z_2$')
```

```{figure} impedance-series-equivalent.svg
---
height: 120px
name: impedance-series-equivalent
---
```

### Equivalent Impedance: Parallel

Two elements are in parallel when they are connected to the same two nodes.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='impedance-parallel.svg') as d:
    d += (Z1 := elm.ResistorIEC().up().label('$Z_1$'))
    d += elm.Line().right().length(2)
    d += elm.ResistorIEC().down().label('$Z_2$', loc='bottom')
    d += elm.Line().left().tox(Z1.start)
```

```{figure} impedance-parallel.svg
---
height: 240px
name: impedance-parallel
---
```

When two impedances are in parallel they can be redrawn as a single impedance

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='impedance-parallel-equivalent.svg') as d:
    d += elm.ResistorIEC().up().label('$Y_1+Y_2$', loc='bottom')
```

```{figure} impedance-parallel-equivalent.svg
---
height: 240px
name: impedance-parallel-equivalent
---
```

```{index} Admittance

```

The admittances add. Admittance is defined as the complex inverse of impedance

$$ Y=\frac{1}{Z} $$

```{index} Siemens

```

and has a unit of Siemens (S). Therefore,

$$ \frac{1}{Z_P}=\frac{1}{Z_1}+\frac{1}{Z_2} $$

Solving for $Z_P$ and adding additional impedances

$$ Z_P=\frac{1}{\frac{1}{Z_1}+\frac{1}{Z_2}+\dots+\frac{1}{Z_N}} $$

The value of two impedances in parallel is commonly expressed as

$$ Z_P=\frac{Z_1Z_2}{Z_1+Z_2} $$

%%%%%%%%%%%%%%%FIXED SECTIONS to HERE

## Analysis Methods and Theorems with Alternating Current

```{code-cell} ipython3
:tags: [remove-input, remove-output]

from schemdraw import flow

with schemdraw.Drawing(file='phasor-domain-flowchart.svg') as d:
    d.config(fontsize=15, unit=2)
    d += (start := flow.Circle(r=0.8).label('Start'))
    d += flow.Arrow().right().at(start.E).length(1.2)
    d += (tp := flow.RoundBox(w=3.6, h=2).anchor('W').label('Time-domain\nProblem').fill('#cfe0f7'))
    d += flow.Arrow().up().at(tp.N).length(2.4).label('Phasor\nTransformation', loc='top')
    d += (pp := flow.RoundBox(w=3.6, h=2).anchor('S').label('Phasor-domain\nProblem').fill('#f8d3d3'))
    d += flow.Arrow().right().at(pp.E).length(4).label('Algebra')
    d += (ps := flow.RoundBox(w=3.6, h=2).anchor('W').label('Phasor-domain\nSolution').fill('#f8d3d3'))
    d += flow.Arrow().down().at(ps.S).length(2.4).label('Inverse Phasor\nTransformation', loc='top')
    d += (ts := flow.RoundBox(w=3.6, h=2).anchor('N').label('Time-domain\nSolution').fill('#cfe0f7'))
    d += flow.Arrow().at(tp.E).to(ts.W).label('Differential\nEquations')
    d += flow.Arrow().right().at(ts.E).length(1.2)
    d += flow.Circle(r=0.8).anchor('W').label('End')
```

```{figure} phasor-domain-flowchart.svg
---
height: 300px
name: phasor-domain-flowchart
---
```

### Voltage Divider

```{index} Voltage Divider

```

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='ac-voltage-divider.svg') as d:
    d += (Vs := elm.SourceV().up().label('$v_I(t)$'))
    d += elm.Resistor().right().label('$R$\n$1~\\mathrm{k\\Omega}$')
    d += elm.Inductor().down().label('$L$\n$100~\\mathrm{mH}$', loc='bottom').label(['+', '$v_O(t)$', '-'], loc='top')
    d += elm.Line().left().tox(Vs.start)
```

`````{admonition} Example


```{figure} ac-voltage-divider.svg
---
height: 300px
name: ac-voltage-divider
---
```

Find $v_O(t)$ given that $v_I(t)=4\cos(10000t+45^\circ)~\text{V}$.

````{admonition} Solution
:class: tip, dropdown
First, transform the problem to the phasor domain. The amplitude and phase angle of the input voltage become the phasor

$$ V_I=4\angle{45^\circ}~\text{V} $$

The angular frequency is $\omega=10000~\text{rad/s}$. We need it to find the impedance of the inductor

$$ Z_L=j\omega{L}=j(10000~\text{rad/s})(100~\text{mH})=j1000~\Omega $$

The impedance of the resistor is just its resistance, $1000~\Omega$.

Now the circuit is a voltage divider, just like the ones with resistors, except that the arithmetic uses complex numbers

$$ V_O=V_I\left[\frac{Z_L}{R+Z_L}\right]=(4\angle{45^\circ}~\text{V})\left[\frac{j1000}{1000+j1000}\right] $$

Division is easier in polar form, so convert the numerator and the denominator

$$ V_O=(4\angle{45^\circ}~\text{V})\left[\frac{1000\angle{90^\circ}}{1414\angle{45^\circ}}\right]=(4\angle{45^\circ}~\text{V})(0.707\angle{45^\circ})=2.83\angle{90^\circ}~\text{V} $$

Finally, transform back to the time domain. The frequency has not changed.

$$ v_O(t)=2.83\cos(10000t+90^\circ)~\text{V} $$
````

`````

### Current Divider

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='ac-current-divider.svg') as d:
    d += (Is := elm.SourceI().up().label('$i_I(t)$'))
    d += elm.Line().right()
    d.push()
    d += elm.Resistor().down().label('$R$\n$500~\\Omega$', loc='top')
    d.pop()
    d += elm.Line().right()
    d += (C := elm.Capacitor().down().label('$C$\n$1~\\mathrm{\\mu F}$', loc='top'))
    d += elm.CurrentLabelInline(direction='in').at(C).label('$i_O(t)$', loc='bottom')
    d += elm.Line().left().tox(Is.start)
```

`````{admonition} Example


```{figure} ac-current-divider.svg
---
height: 300px
name: ac-current-divider
---
```

Find $i_O(t)$ given that $i_I(t)=400\cos(1000t-30^\circ)~\text{mA}$.

````{admonition} Solution
:class: tip, dropdown
Transform the input current to a phasor

$$ I_I=400\angle{-30^\circ}~\text{mA} $$

The angular frequency is $\omega=1000~\text{rad/s}$, so the impedance of the capacitor is

$$ Z_C=\frac{-j}{\omega{C}}=\frac{-j}{(1000~\text{rad/s})(1~\mu\text{F})}=-j1000~\Omega $$

Use the current divider. As with two resistors, the impedance in the numerator is the one that $I_O$ does *not* flow through

$$ I_O=I_I\left[\frac{R}{R+Z_C}\right]=(400\angle{-30^\circ}~\text{mA})\left[\frac{500}{500-j1000}\right] $$

Convert the denominator to polar form and divide

$$ I_O=(400\angle{-30^\circ}~\text{mA})\left[\frac{500\angle{0^\circ}}{1118\angle{-63.4^\circ}}\right]=(400\angle{-30^\circ}~\text{mA})(0.447\angle{63.4^\circ})=179\angle{33.4^\circ}~\text{mA} $$

Transform back to the time domain

$$ i_O(t)=179\cos(1000t+33.4^\circ)~\text{mA} $$
````

`````

### Mesh Analysis

```{index} Mesh Analysis

```

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='ac-mesh-example.svg') as d:
    d += (Vs := elm.SourceV().up().length(6).label('$V_S$\n$12\\angle 0^\\circ$ V'))
    d += elm.Resistor().right().label('$R_1$\n$4~\\Omega$')
    d.push()
    d += elm.Capacitor().down().label('$C$\n$-j4~\\Omega$', loc='bottom')
    d += elm.Resistor().down().label('$R_2$\n$2~\\Omega$', loc='bottom').label(['+', '$V_O$', '-'], loc='top')
    d.pop()
    d += (L := elm.Inductor().right().label('$L$\n$j2~\\Omega$'))
    d += elm.SourceI().up().length(6).at((L.end.x, Vs.start.y)).label('$I_S$\n$4\\angle 90^\\circ$ A', loc='bottom')
    d += elm.Line().at(Vs.start).tox(L.end)

with schemdraw.Drawing(file='ac-mesh-example-currents.svg') as d:
    d += (Vs := elm.SourceV().up().length(6).label('$V_S$\n$12\\angle 0^\\circ$ V'))
    d += elm.Resistor().right().label('$R_1$\n$4~\\Omega$')
    d.push()
    d += elm.Capacitor().down().label('$C$\n$-j4~\\Omega$', loc='bottom')
    d += elm.Resistor().down().label('$R_2$\n$2~\\Omega$', loc='bottom').label(['+', '$V_O$', '-'], loc='top')
    d.pop()
    d += (L := elm.Inductor().right().label('$L$\n$j2~\\Omega$'))
    d += elm.SourceI().up().length(6).at((L.end.x, Vs.start.y)).label('$I_S$\n$4\\angle 90^\\circ$ A', loc='bottom')
    d += elm.Line().at(Vs.start).tox(L.end)
    d += elm.LoopArrow(direction='cw', width=1.4, height=1.8).at((1.45, 3)).label('$I_1$').color('red')
    d += elm.LoopArrow(direction='cw', width=1.4, height=1.8).at((4.5, 3)).label('$I_2$').color('blue')
```

`````{admonition} Example


```{figure} ac-mesh-example.svg
---
height: 330px
name: ac-mesh-example
---
```

Find $V_O$.

````{admonition} Solution
:class: tip, dropdown
The sources and impedances are already given in the phasor domain, so we can go straight to mesh analysis. Assign two clockwise mesh currents, $I_1$ on the left and $I_2$ on the right.

```{figure} ac-mesh-example-currents.svg
---
height: 330px
name: ac-mesh-example-currents
---
```

The current supply is only affected by $I_2$. It points up and $I_2$ flows down through it, so

$$ I_2=-I_S=-4\angle{90^\circ}~\text{A}=-j4~\text{A} $$

Write a KVL for the left mesh. Both mesh currents flow through the capacitor and $R_2$, in opposite directions

$$ (12~\text{V})-(4~\Omega)I_1-(2-j4~\Omega)(I_1-I_2)=0 $$

Collect the $I_1$ terms and substitute $I_2=-j4~\text{A}$

$$ (6-j4~\Omega)I_1=(12~\text{V})+(2-j4~\Omega)(-j4~\text{A})=-4-j8~\text{V} $$

Solving for $I_1$

$$ I_1=\frac{-4-j8~\text{V}}{6-j4~\Omega}=0.154-j1.231~\text{A} $$

The current down through $R_2$ is

$$ I_1-I_2=(0.154-j1.231~\text{A})-(-j4~\text{A})=0.154+j2.769~\text{A} $$

and Ohm's law gives the output voltage

$$ V_O=(2~\Omega)(I_1-I_2)=0.308+j5.538~\text{V}=5.55\angle{86.8^\circ}~\text{V} $$

Notice that we did not need the value of the inductor. It is in series with a current supply, so it does not affect the current in that branch.
````

`````

### Nodal Analysis

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='ac-nodal-example-1.svg') as d:
    d += (Vs := elm.SourceV().up().label('$V_S$\n$6\\angle 0^\\circ$ V'))
    d += elm.Inductor().right().label('$L$\n$j2~\\Omega$')
    d.push()
    d += (Is := elm.SourceI().down().label('$I_S$\n$4\\angle 45^\\circ$ A', loc='top'))
    d += elm.GroundSignal()
    d.pop()
    d += elm.Capacitor().right().label('$C$\n$-j1~\\Omega$')
    d += elm.Resistor().down().label('$R_2$\n$2~\\Omega$', loc='bottom').label(['+', '$V_O$', '-'], loc='top')
    d += elm.Line().left().tox(Vs.start)
```

`````{admonition} Example


```{figure} ac-nodal-example-1.svg
---
height: 300px
name: ac-nodal-example-1
---
```

Find $V_O$.

````{admonition} Solution
:class: tip, dropdown
The bottom node is the reference. Label the node at the top of the current supply $V_1$. The capacitor and $R_2$ are in series, so we can treat them as a single impedance

$$ Z=2-j1~\Omega $$

Write a KCL at $V_1$ using the currents leaving the node. The current supply points down, away from the node, so its current is positive

$$ \frac{V_1-6}{j2~\Omega}+4\angle{45^\circ}~\text{A}+\frac{V_1}{2-j1~\Omega}=0 $$

Collect the $V_1$ terms on the left

$$ V_1\left[\frac{1}{j2}+\frac{1}{2-j1}\right]=\frac{6}{j2}-4\angle{45^\circ} $$

Addition is easier in rectangular form. Since $\frac{1}{j2}=-j0.5$, $\frac{1}{2-j1}=0.4+j0.2$ and $4\angle{45^\circ}=2.828+j2.828$

$$ V_1(0.4-j0.3)=-2.828-j5.828 $$

Solving for $V_1$

$$ V_1=\frac{-2.828-j5.828}{0.4-j0.3}=2.469-j12.720~\text{V}=12.96\angle{-79.0^\circ}~\text{V} $$

$V_O$ is the voltage across $R_2$, which we can find with a voltage divider

$$ V_O=V_1\left[\frac{2}{2-j1}\right]=(12.96\angle{-79.0^\circ}~\text{V})(0.894\angle{26.6^\circ})=11.59\angle{-52.5^\circ}~\text{V} $$
````

`````

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='ac-nodal-example-2.svg') as d:
    d += (Left := elm.Line().up())
    d.push()
    d += elm.Line().up().length(2)
    d += elm.SourceV().right().length(6).reverse().label('$V_S$\n$12\\angle 0^\\circ$ V')
    d += elm.Line().down().length(2)
    d.pop()
    d += elm.Resistor().right().label('$R_1$\n$2~\\Omega$')
    d.push()
    d += (R2 := elm.Resistor().down().label('$R_2$\n$2~\\Omega$', loc='top'))
    d += elm.CurrentLabelInline(direction='in', ofst=0.8).at(R2).reverse().label('$I_O$', loc='bottom')
    d += elm.GroundSignal().at(R2.end)
    d.pop()
    d += elm.Capacitor().right().label('$C$\n$-j2~\\Omega$')
    d += elm.Resistor().down().label('$R_3$\n$2~\\Omega$', loc='bottom')
    d += elm.Inductor().left().label('$L$\n$j2~\\Omega$', loc='bottom')
    d += elm.Line().left().tox(Left.start)
```

`````{admonition} Example


```{figure} ac-nodal-example-2.svg
---
height: 330px
name: ac-nodal-example-2
---
```

Find $I_O$.

````{admonition} Solution
:class: tip, dropdown
Start with the reference node. The wire on the left connects the bottom of the circuit to the left side of $R_1$ and to the positive side of $V_S$, so all of these are at $0~\text{V}$.

The negative side of $V_S$ is connected to the node on the right. That node must be $12~\text{V}$ below the reference

$$ V_2=-12\angle{0^\circ}~\text{V}=-12~\text{V} $$

The only unknown is the voltage at the node in the middle, where $R_1$, $R_2$ and the capacitor meet. Call it $V_1$ and write a KCL using the currents leaving the node

$$ \frac{V_1}{2~\Omega}+\frac{V_1}{2~\Omega}+\frac{V_1-(-12~\text{V})}{-j2~\Omega}=0 $$

Since $\frac{1}{-j2}=j0.5$ this becomes

$$ V_1(1+j0.5)=-(j0.5)(12)=-j6 $$

Solving for $V_1$

$$ V_1=\frac{-j6}{1+j0.5}=-2.4-j4.8~\text{V} $$

$I_O$ flows up through $R_2$, from the reference to $V_1$, so

$$ I_O=\frac{0-V_1}{2~\Omega}=1.2+j2.4~\text{A}=2.68\angle{63.4^\circ}~\text{A} $$

Notice that $R_3$ and the inductor do not appear in the solution. The voltage supply sets the voltage at the node on the right, so the current through them has no effect on $V_1$.
````

`````

### Superposition

```{index} Superposition

```

Superposition works the same way with phasors as it did in the {ref}`content:chapter:superposition` chapter. Select one independent supply at a time, replace the others with their ideal impedances (a short for a voltage supply and an open for a current supply), solve, and then add the results. The only difference is that the values are complex numbers.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='ac-superposition-voltage.svg') as d:
    d += (Vs := elm.SourceV().up().length(6).label('$V_S$\n$12\\angle 0^\\circ$ V'))
    d += elm.Resistor().right().label('$R_1$\n$4~\\Omega$')
    d.push()
    d += elm.Capacitor().down().label('$C$\n$-j4~\\Omega$', loc='bottom')
    d += elm.Resistor().down().label('$R_2$\n$2~\\Omega$', loc='bottom').label(['+', '$V_O^{(1)}$', '-'], loc='top')
    d.pop()
    d += (L := elm.Inductor().right().label('$L$\n$j2~\\Omega$'))
    d += elm.Line().down().length(2).dot(open=True)
    d += elm.Line().at((L.end.x, Vs.start.y)).up().length(2).dot(open=True)
    d += elm.Line().at(Vs.start).tox(L.end)

with schemdraw.Drawing(file='ac-superposition-current.svg') as d:
    d += (Short := elm.Line().up().length(6))
    d += elm.Resistor().right().label('$R_1$\n$4~\\Omega$')
    d.push()
    d += elm.Capacitor().down().label('$C$\n$-j4~\\Omega$', loc='bottom')
    d += elm.Resistor().down().label('$R_2$\n$2~\\Omega$', loc='bottom').label(['+', '$V_O^{(2)}$', '-'], loc='top')
    d.pop()
    d += (L := elm.Inductor().right().label('$L$\n$j2~\\Omega$'))
    d += elm.SourceI().up().length(6).at((L.end.x, Short.start.y)).label('$I_S$\n$4\\angle 90^\\circ$ A', loc='bottom')
    d += elm.Line().at(Short.start).tox(L.end)
```

`````{admonition} Example
Use superposition to find $V_O$ in the [circuit from the mesh analysis example](ac-mesh-example).

````{admonition} Solution
:class: tip, dropdown
Start with the voltage supply. Replace the current supply with an open.

```{figure} ac-superposition-voltage.svg
---
height: 330px
name: ac-superposition-voltage
---
```

No current flows through the inductor. That leaves a voltage divider made up of $R_1$, the capacitor and $R_2$

$$ V_O^{(1)}=(12\angle{0^\circ}~\text{V})\left[\frac{2}{4+2-j4}\right]=2.769+j1.846~\text{V} $$

Next, the current supply. Replace the voltage supply with a short.

```{figure} ac-superposition-current.svg
---
height: 330px
name: ac-superposition-current
---
```

The current from the supply splits between $R_1$ and the branch with the capacitor and $R_2$. Use a current divider to find the current through $R_2$ and Ohm's law to find the voltage

$$ V_O^{(2)}=(4\angle{90^\circ}~\text{A})\left[\frac{4}{4+2-j4}\right](2~\Omega)=-2.462+j3.692~\text{V} $$

Both voltages have the polarity marked in the original circuit, so add them

$$ V_O=V_O^{(1)}+V_O^{(2)}=0.308+j5.538~\text{V}=5.55\angle{86.8^\circ}~\text{V} $$

This is the same answer we found using mesh analysis.
````

`````

We had a choice of methods in this example because both supplies operate at the same frequency. When the supplies operate at *different* frequencies we must use superposition. The impedances of the capacitors and inductors depend on $\omega$, so the circuit has different impedances for each supply. Find the impedances again each time you select a supply with a different frequency.

There is one more thing to watch for. Phasors can only be added if they have the same frequency. When the frequencies are different, convert each result back to a function of time first and then add the functions.

### Thevenin's Theorem

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='thevenin-differential-equations.svg') as d:
    d += elm.SourceV().up().label('$v_S(t)$\n$50 \\angle 30^\circ$ V')
    d += elm.Inductor().right().label('$L$\n$j20~\\Omega$')
    d.push()
    d += (R := elm.Resistor().right().label('$R$\n$10~\\Omega$').dot().label('A', loc='right'))
    d.pop()
    d += elm.Capacitor().down().label('$C$\n$-j10~\\Omega$', loc='top').label(['+', '$v_{OC}$', '-'], loc='bot', ofst=(0,3))
    d.push()
    d += elm.Line().right().dot().label('B', loc='right')
    d.pop()
    d += elm.Line().left()
    d.move_from(R.end,0,0)

with schemdraw.Drawing(file='thevenin-differential-equations-mesh.svg') as d:
    d += (VS := elm.SourceV().up().label('$v_S(t)$\n$50 \\angle 30^\circ$ V'))
    d += (L := elm.Inductor().right().label('$L$\n$j20~\\Omega$'))
    d.push()
    d += (R := elm.Resistor().right().label('$R$\n$10~\\Omega$').dot().label('A', loc='right'))
    d.pop()
    d += (C := elm.Capacitor().down().label('$C$\n$-j10~\\Omega$', loc='bot').label(['+', '$v_{OC}$', '-'], loc='bot', ofst=(0,3)))
    d.push()
    d += elm.Line().right().dot().label('B', loc='right')
    d.pop()
    d += (LN := elm.Line().left())
    d.move_from(R.end,0,0)
    d += elm.LoopCurrent([L,C,LN,VS], pad = 0.5).label('$I$').color('red')

with schemdraw.Drawing(file='thevenin-differential-equations-voltages.svg') as d:
    d += (VS := elm.SourceV().up().label('$v_S(t)$\n$50 \\angle 30^\circ$ V'))
    d += (L := elm.Inductor().right().label(['+', '$L$\n$j20~\\Omega$', '-'])).label('$100 \\angle 30^\circ$ V', loc='bot').length(4)
    d.push()
    d += (R := elm.Resistor().right().label(['+', '$R$\n$10~\\Omega$', '-']).label('$0 \\angle 0^\circ$ V', loc='bot').dot().label('A', loc='right'))
    d.pop()
    d += (C := elm.Capacitor().down().label('$50 \\angle -150^\circ$ V', loc='top').label(['+', '$v_{OC}$', '-'], loc='bot', ofst=(0,3)).label(['+', '$-j10~\\Omega$', '-'], loc='bot'))
    d.push()
    d += elm.Line().right().dot().label('B', loc='right')
    d.pop()
    d += (LN := elm.Line().left().length(4))
    d.move_from(R.end,0,0)


```

```{index} Thevenin's Theorem

```

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='thevenin-differential-equations-impedance.svg') as d:
    d += (Short := elm.Line().up())
    d += elm.Inductor().right().label('$L$\n$j20~\\Omega$')
    d.push()
    d += (R := elm.Resistor().right().label('$R$\n$10~\\Omega$').dot().label('A', loc='right'))
    d.pop()
    d += elm.Capacitor().down().label('$C$\n$-j10~\\Omega$', loc='bottom')
    d += elm.Line().right().dot().label('B', loc='right')
    d += elm.Line().at(Short.start).tox(R.start)
    d += elm.Arrow().left().at((R.end.x + 1, R.end.y - 1.5)).length(1).label('$Z_{TH}$', loc='left')
```

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='thevenin-differential-equations-equivalent.svg') as d:
    d += (Vth := elm.SourceV().up().label('$V_{TH}$\n$50\\angle -150^\\circ$ V'))
    d += (Zth := elm.ResistorIEC().right().length(4).label('$Z_{TH}$\n$10-j20~\\Omega$').dot().label('A', loc='right'))
    d += elm.Line().at(Vth.start).tox(Zth.end).dot().label('B', loc='right')
```

`````{admonition} Example


```{figure} thevenin-differential-equations.svg
---
height: 300px
name: thevenin-differential-equations
---
```

Find the Thevenin equivalent of the circuit above.

````{admonition} Solution
:class: tip, dropdown
Find $V\tss{OC}$ first. The load is already removed in this example so there is already an open circuit where the load will connect. Find the voltage across that open.

```{figure} thevenin-differential-equations-mesh.svg
---
height: 300px
name: thevenin-differential-equations-mesh
---
```

We can find $I$ using mesh analysis on the single mesh.

$$ (50\angle{30^\circ}~\text{V})-(j20~\Omega)I-(-j10~\Omega)I=0 $$

so

$$ I=\frac{(50\angle{30^\circ}~\text{V})}{(j10~\Omega)}=(5\angle{-60^\circ}~\text{A}) $$

Using $I$ we can find the voltage across the inductor and capacitor

$$ V_L=(5\angle{-60^\circ}~\text{A})(j20~\Omega)=(100\angle{30^\circ}~\text{V}) $$

and

$$ V_C=(5\angle{-60^\circ}~\text{A})(-j10~\Omega)=(50\angle{-150^\circ}~\text{V}) $$

There is no current through the resistor since it is not part of a closed path. Therefore there is no voltage across it. We can label all of these voltages on the schematic

```{figure} thevenin-differential-equations-voltages.svg
---
height: 300px
name: thevenin-differential-equations-voltages
---
```

Now we can write a KVL that includes the unknown $V_{OC}$. I chose to move over the capacitor, resistor, and open since it is the shortest loop that included $V_{OC}$.

$$ (50\angle{-150^\circ}~\text{V})-(0~\text{V})-V_{OC}=0 $$

which reduces to

$$ V_{OC}=50\angle{-150^\circ}~\text{V}=V_{TH} $$

which is the Thevenin voltage.
Next, we find $Z\tss{TH}$. There are no dependent supplies in this circuit so we can treat it as an equivalent impedance problem. This is method \#1 presented in the Thevenin section. Replace the voltage supply with its ideal impedance, a short.

```{figure} thevenin-differential-equations-impedance.svg
---
height: 300px
name: thevenin-differential-equations-impedance
---
```

For this circuit

$$ Z\tss{TH}=R+(L||C)=10-j20~\Omega $$

We can now draw the Thevenin equivalent circuit since we have both $V\tss{TH}$ and $Z\tss{TH}$.

```{figure} thevenin-differential-equations-equivalent.svg
---
height: 300px
name: thevenin-differential-equations-equivalent
---
```


````
`````

### Norton's Theorem

```{index} Norton's Theorem

```

A Norton equivalent is a current supply in parallel with an impedance. The impedance is the same as the Thevenin impedance. The current is the short circuit current, $I_{SC}$, which is the current that flows from A to B when they are connected by a short.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='ac-norton-short-circuit.svg') as d:
    d += (Vs := elm.SourceV().up().label('$V_S$\n$50\\angle 30^\\circ$ V'))
    d += elm.Inductor().right().label('$L$\n$j20~\\Omega$')
    d += elm.Dot().color('red').label('$V_1$', color='red')
    d.push()
    d += elm.Capacitor().down().label('$C$\n$-j10~\\Omega$', loc='bottom')
    d.pop()
    d += (R := elm.Resistor().right().label('$R$\n$10~\\Omega$').dot().label('A', loc='right'))
    d += (Short := elm.Line().down())
    d += elm.CurrentLabelInline(direction='in', ofst=0).at(Short).label('$I_{SC}$', loc='bottom')
    d += elm.Dot().label('B', loc='right')
    d += elm.Line().left().tox(Vs.start)

with schemdraw.Drawing(file='ac-norton-equivalent.svg') as d:
    d += (In := elm.SourceI().up().label('$I_N$\n$2.24\\angle -86.6^\\circ$ A'))
    d += elm.Line().right()
    d.push()
    d += elm.ResistorIEC().down().label('$Z_{TH}$\n$10-j20~\\Omega$', loc='bottom')
    d.pop()
    d += (LineT := elm.Line().right().dot().label('A', loc='right'))
    d += elm.Line().at(In.start).tox(LineT.end).dot().label('B', loc='right')
```

`````{admonition} Example
Find the Norton equivalent of the [circuit from the Thevenin example](thevenin-differential-equations).

````{admonition} Solution
:class: tip, dropdown
Connect A to B with a short and label the current through it. Node B is the reference and $V_1$ is the only unknown node voltage.

```{figure} ac-norton-short-circuit.svg
---
height: 300px
name: ac-norton-short-circuit
---
```

Write a KCL at $V_1$ using the currents leaving the node. With the short in place, $R$ is connected between $V_1$ and the reference

$$ \frac{V_1-50\angle{30^\circ}}{j20~\Omega}+\frac{V_1}{-j10~\Omega}+\frac{V_1}{10~\Omega}=0 $$

Collect the $V_1$ terms on the left

$$ V_1(0.1+j0.05)=\frac{50\angle{30^\circ}}{20\angle{90^\circ}}=2.5\angle{-60^\circ} $$

Solving for $V_1$

$$ V_1=\frac{2.5\angle{-60^\circ}}{0.1118\angle{26.6^\circ}}=22.4\angle{-86.6^\circ}~\text{V} $$

The short circuit current is the current through $R$

$$ I_N=I_{SC}=\frac{V_1}{R}=\frac{22.4\angle{-86.6^\circ}~\text{V}}{10~\Omega}=2.24\angle{-86.6^\circ}~\text{A} $$

We already found the impedance in the Thevenin example

$$ Z_{TH}=10-j20~\Omega $$

The Norton equivalent is

```{figure} ac-norton-equivalent.svg
---
height: 300px
name: ac-norton-equivalent
---
```

We can check this result against the Thevenin equivalent. The two are related by Ohm's law

$$ I_N=\frac{V_{TH}}{Z_{TH}}=\frac{50\angle{-150^\circ}~\text{V}}{10-j20~\Omega}=\frac{50\angle{-150^\circ}~\text{V}}{22.4\angle{-63.4^\circ}~\Omega}=2.24\angle{-86.6^\circ}~\text{A} $$
````

`````

### Source Conversions

```{index} Source Conversions

```

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='ac-source-conversion.svg') as d:
    d += (V1 := elm.SourceV().up().label('$2+j2$ V'))
    d += elm.Resistor().right().label('$1~\\Omega$')
    d += elm.Inductor().right().label('$j1~\\Omega$')
    d += elm.SourceV().right().label('$6\\angle 0^\\circ$ V')
    d.push()
    d += (RO := elm.Resistor().down().label('$1~\\Omega$', loc='top'))
    d += elm.CurrentLabelInline(direction='in').at(RO).label('$I_O$', loc='bottom')
    d.pop()
    d += elm.Resistor().right().label('$1~\\Omega$')
    d += elm.Capacitor().down().label('$-j1~\\Omega$', loc='bottom')
    d += elm.Line().left().tox(V1.start)
```

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='ac-source-conversion-combined.svg') as d:
    d += (V1 := elm.SourceV().up().label('$8+j2$ V'))
    d += elm.ResistorIEC().right().label('$1+j1~\\Omega$')
    d.push()
    d += (RO := elm.Resistor().down().label('$1~\\Omega$', loc='top'))
    d += elm.CurrentLabelInline(direction='in').at(RO).label('$I_O$', loc='bottom')
    d.pop()
    d += elm.Line().right()
    d += elm.ResistorIEC().down().label('$1-j1~\\Omega$', loc='bottom')
    d += elm.Line().left().tox(V1.start)
```

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='ac-source-conversion-norton.svg') as d:
    d += (I1 := elm.SourceI().up().label('$5-j3$ A'))
    d += elm.Line().right()
    d.push()
    d += elm.ResistorIEC().down().label('$1+j1~\\Omega$', loc='top')
    d.pop()
    d += elm.Line().right()
    d.push()
    d += (RO := elm.Resistor().down().label('$1~\\Omega$', loc='top'))
    d += elm.CurrentLabelInline(direction='in').at(RO).label('$I_O$', loc='bottom')
    d.pop()
    d += elm.Line().right()
    d += elm.ResistorIEC().down().label('$1-j1~\\Omega$', loc='bottom')
    d += elm.Line().left().tox(I1.start)
```

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='ac-source-conversion-parallel.svg') as d:
    d += (I1 := elm.SourceI().up().label('$5-j3$ A'))
    d += elm.Line().right()
    d.push()
    d += elm.ResistorIEC().down().label('$1~\\Omega$', loc='top')
    d.pop()
    d += elm.Line().right()
    d += (RO := elm.Resistor().down().label('$1~\\Omega$', loc='top'))
    d += elm.CurrentLabelInline(direction='in').at(RO).label('$I_O$', loc='bottom')
    d += elm.Line().at(RO.end).tox(I1.start)
```

`````{admonition} Example


```{figure} ac-source-conversion.svg
---
height: 300px
name: ac-source-conversion
---
```

Find $I_O$

````{admonition} Solution
:class: tip, dropdown
First, look for any impedances that are in series/parallel. The $1~\Omega$ resistor on the left and the $j1~\Omega$ inductor are in series. Also, the $1~\Omega$ resistor on the right and the $-j1~\Omega$ capacitor are in series. Both combinations are shown in the schematic below as a generic impedance. They appear as a box with an impedance label.

Second, look for voltage supplies in series or current supplies in parallel. In this case the two voltage supplies are in series. Their polarities match so they add together. Take a moment to practice these calculations either on your calculator or by hand.

```{figure} ac-source-conversion-combined.svg
---
height: 300px
name: ac-source-conversion-combined
---
```

No more impedances or sources can be combined yet. Now we consider if we can perform any source transformations. There are no current sources so there are no Norton equivalents to consider. There is a voltage source so we can consider whether it is a Thevenin equivalent. Does it have an impedance in series? Yes, the $1+j1~\Omega$ impedance. Those two components can be transformed into a Norton equivalent and reconnected to the rest of the circuit as the load.

```{figure} ac-source-conversion-norton.svg
---
height: 300px
name: ac-source-conversion-norton
---
```

Note that the current of the Norton equivalent is $(8+j2~\text{V})/(1+j1~\Omega)=(5-j3~\text{A})$

After the transformation we can again look for impedances in series/parallel, voltage sources in series, or current supplies in parallel. The $1+j1~\Omega$ and $1-j1~\Omega$ impedances are in parallel. They are not next to each other but they are connected to the same two nodes.

```{figure} ac-source-conversion-parallel.svg
---
height: 300px
name: ac-source-conversion-parallel
---
```

Those two impedances combine to a $1~\Omega$ impedance.

From this point we can use a simple current divider to find $I_O$.

$$ I_O=(5-j3~\text{A})\left[\frac{1}{1+1}\right]=2.5-j1.5~\text{A}=2.915\angle{-30.96^\circ}~\text{A} $$
````

`````
