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

(content:chapter:powerinaccircuits)=

# Power in Alternating Current Circuits

```{code-cell} ipython3
:tags: [remove-input, remove-output]
:load: includes/python_imports.py
```

In the early chapters of this book the calculation of power dissipated or supplied by components was simple enough to be embedded within chapters covering the fundamental calculations of circuit analysis.
In the previous chapter we concerned ourselves with the analysis of circuits containing AC sources operating at a single frequency. The result of this analysis led to sinusoidal representations of voltages and currents. In this chapter, we will discover that power dissipation in AC circuits can take many forms. It is critical to understand which form is appropriate for a given application. Therefore power calculations in AC circuits have earned a dedicated chapter.

## Instantaneous Power

Instantaneous power is the power being supplied or dissipated at a single instant in time. If the voltage is defined as

$$ v(t)=V_p\cos(\omega t+\theta_v) $$

and the current as

$$ i(t)=I_p\cos(\omega t+\theta_i) $$

then the instantaneous power can be calculated as

$$ p(t)=v(t)i(t) $$

Notice that the instantaneous power is a time-domain function just as the voltage and current signals used to calculate it are. It can change from instant to instant.

The figure below shows a voltage and current signal on the top plot and the resulting instantaneous power on the bottom. The signals have a frequency of $60~\text{Hz}$ with $V_p=10~\text{V}$, $I_p=5~\text{A}$, $\theta_v=0^\circ$, and $\theta_i=-60^\circ$. Draw a vertical line anywhere on the plot and convince yourself that the product of the two signals on the top is the value of the instantaneous power on the bottom plot.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

import numpy as np
from matplotlib import pyplot as plt

t = np.linspace(0, 1/30, 1000)
w = 2*np.pi*60
v = 10*np.cos(w*t)
i = 5*np.cos(w*t - np.pi/3)

fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(10, 7))
ax1.plot(1000*t, v, color='b', linewidth=2, label='$v(t)$ (V)')
ax1.plot(1000*t, i, color='r', linewidth=2, linestyle='--', label='$i(t)$ (A)')
ax1.set_ylabel('Voltage (V), Current (A)', fontsize=16)
ax2.plot(1000*t, v*i, color='g', linewidth=2, label='$p(t)$ (W)')
ax2.set_ylabel('Power (W)', fontsize=16)
ax2.set_xlabel('Time (ms)', fontsize=16)
ax2.set_xlim(0, 1000/30)
for ax in (ax1, ax2):
    ax.grid(True)
    ax.axhline(y=0, color='k', linewidth=1)
    ax.tick_params(labelsize=14)
    ax.legend(loc='upper left', bbox_to_anchor=(1.01, 1), fontsize=16)
fig.savefig('instantaneous-power.svg', bbox_inches='tight')
plt.close(fig)
```

```{figure} instantaneous-power.svg
---
height: 400px
name: instantaneous-power
---
```

We are often more concerned with the energy supplied or consumed over a period of time. This would require the integration of the instantaneous power over a period of time which is tedious considering our signals are always sinusoidal in the AC case. To characterize the power consumption of a component we will begin to develop alternate means of describing the power supplied or dissipated in AC circuits.

## Average Power

The first means of characterizing power in AC circuits is average power. We must now differentiate between power that is being **dissipated** by a resistor versus power that is being **stored** in a storage element such as a capacitor or inductor. Calculating average power will tell us how much power is being **dissipated** by a circuit.

Recall that you can find the average value of any periodic signal by integrating over a period and dividing by the period. For an instantaneous power signal that would look like

$$ P=\frac{1}{T}\int_t^{t+T}p(\tau)d\tau $$

This integral is written to find the average power for any periodic signal but let's consider two cases, the DC case and the AC case.

### Average DC Power

For this case the voltage and current are constant and will be written using capital V and I respectively. If we use the integral for average power defined above we get

$$ P=\frac{1}{T}\int_t^{t+T}VI~d\tau $$

V and I are constant in this case and therefore can be pulled out in front of the integral

$$ P=\frac{VI}{T}\int_t^{t+T}~d\tau $$

leading to

$$ P=\left.\frac{VI}{T}~\tau\right|_t^{t+T} $$

and

$$ P=\frac{VI}{T}~\left[t+T-t\right] $$

the two t's cancel as well as the two periods T leading to

$$ P=VI $$

Looks familiar? When we were calculating DC power earlier we were really calculating average power which is equivalent to instantaneous power for the DC case only. This may seem trivial right now but is a building block for a more common way to characterize power in AC circuits. We'll get to that soon but first the other case I want to show you.

### Average AC Power

The AC case is a bit more involved but we'll get through it. The voltage and current are defined as time-domain sinusoidal signals as we did previously.

$$ v(t)=V_p\cos(\omega t+\theta_v) $$

$$ i(t)=I_p\cos(\omega t+\theta_i) $$

Starting with our average power integral we have

$$ P=\frac{1}{T}\int_t^{t+T}p(\tau)d\tau $$

Replacing the instantaneous power with the voltage and current signals leads to

$$ P=\frac{1}{T}\int_t^{t+T}v(\tau)i(\tau)d\tau $$

Substituting for $v(\tau)$ and $i(\tau)$ and rearranging things a bit thanks to commutativity gives us

$$ P=\frac{1}{T}\int_t^{t+T}V_pI_p\cos(\omega \tau+\theta_v)\cos(\omega \tau+\theta_i)d\tau $$

and applying a trigonometric identity to the product of cosines

$$ P=\frac{1}{T}\int_t^{t+T}V_pI_p\frac{\cos(\theta_v-\theta_i)+\cos(2\omega \tau+\theta_v+\theta_i)}{2}d\tau $$

$V_p$, $I_p$, and the 2 are constants and are moved to the outside of the integral and the two terms left inside the integral are broken up into two integrals

$$ P=\frac{V_pI_p}{2T}\left[\int_t^{t+T}\cos(\theta_v-\theta_i)d\tau+\int_t^{t+T}\cos(2\omega \tau+\theta_v+\theta_i)d\tau\right] $$

The first cosine doesn't vary with the variable of integration, $\tau$, and is therefore constant and can be moved to the outside of the integral

$$ P=\frac{V_pI_p}{2T}\left[\cos(\theta_v-\theta_i)\int_t^{t+T}d\tau+\int_t^{t+T}\cos(2\omega \tau+\theta_v+\theta_i)d\tau\right] $$

and evaluating that integral (on the left) gives us

$$ P=\frac{V_pI_p}{2T}\left[\cos(\theta_v-\theta_i)\left[\left.\tau\right|_t^{t+T}\right]+\int_t^{t+T}\cos(2\omega \tau+\theta_v+\theta_i)d\tau\right] $$

and

$$ P=\frac{V_pI_p}{2T}\left[\cos(\theta_v-\theta_i)\left[t+T-t\right]+\int_t^{t+T}\cos(2\omega \tau+\theta_v+\theta_i)d\tau\right] $$

which eliminates $t$ from the first term. The integral on the right is periodic with respect to the variable of integration, $\tau$. Since that integral spans a period of the signal, the areas of the function above the axis and below the axis cancel leaving zero thus eliminating the entire second term.

$$ P=\frac{V_pI_p}{2T}\left[\cos(\theta_v-\theta_i)T\right] $$

Lastly, the $T$'s cancel leaving

$$ P=\frac{V_pI_p}{2}\left[\cos(\theta_v-\theta_i)\right] $$

Now we can look closely at this final expression for the average power dissipated by a component with a sinusoidal voltage and current. The average power depends on the magnitudes of the voltage and current. This is trivial and hopefully intuitive. What usually is not intuitive is the fact that the average power is also dependent on the phase shift of the voltage and current. When there is no difference in the phase angles, the average power is one-half the product of the peak voltage and peak current. Any change in the phase shift will decrease the average power.

We can use the table below to summarize these sections

| | Instantaneous | Average |
| :---: | :---: | :---: |
| DC | $P=VI$ | $P=VI$ |
| AC | $p(t)=v(t)i(t)$ | $P=\frac{V_pI_p}{2}\left[\cos(\theta_v-\theta_i)\right]$ |

From this, we can take away the following

- For DC signals there is no difference between the instantaneous and average powers
- The instantaneous AC power is calculated in a similar manner to that of the DC power but it is time variant resulting in a time-domain function
- The average AC power is dependent on the phase shift between the voltage and current
- The maximum value of average AC power is found when there is no phase shift, i.e. $\theta_v-\theta_i$ is zero

## Effective Power (RMS)

The average power tells us how much power a component dissipates, but finding it for an AC circuit takes more work than for a DC circuit. For a DC circuit we can simply use $P=VI$, $P=I^2R$, or $P=V^2/R$. It would be convenient to use those same equations for a resistor in an AC circuit, but which values of voltage and current should we use? The voltage and current are always changing. Their peak values only occur for an instant, so using them would overstate the power. Their average values are no help either, because the average of a sinusoid over a full period is zero even though the resistor is clearly dissipating power.

### General Form of RMS Voltage and Current

Instead we look for the constant voltage and current that would deliver the same average power to the resistor. We call these the effective voltage and current, and this approach is known as effective power. Effective power is often referred to as RMS power for reasons that will become apparent at the end of this section. To introduce effective power we will tell the story of two circuits: an AC circuit and a DC circuit. Those circuits are pictured here:

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='rms-ac-circuit.svg') as d:
    d += (Vs := elm.SourceSin().up().label('$v(t)$', loc='top'))
    d += (LineT := elm.Line().right())
    d += (R := elm.Resistor().down().label('$R$', loc='bottom'))
    d += (LineB := elm.Line().left().tox(Vs.start))
    d += elm.CurrentLabelInline(direction='in').at(LineT).label('$i(t)$')
```

```{figure} rms-ac-circuit.svg
---
height: 300px
name: rms-ac-circuit
---
```

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='rms-dc-circuit.svg') as d:
    d += (Vs := elm.Battery().up().label('$V_{eff}$', loc='top').reverse())
    d += (LineT := elm.Line().right())
    d += (R := elm.Resistor().down().label('$R$', loc='bottom'))
    d += (LineB := elm.Line().left().tox(Vs.start))
    d += elm.CurrentLabelInline(direction='in').at(LineT).label('$I_{eff}$')
```

```{figure} rms-dc-circuit.svg
---
height: 300px
name: rms-dc-circuit
---
```

Our goal is to find values for $V_{eff}$ and $I_{eff}$ such that the resistor in the AC circuit dissipates the same power as the resistor in the DC circuit. In other words, the two circuits will be **effectively** the same with regards to the power dissipated by the resistor.

To determine values for the effective voltage and current we will use the form of power $P=I^2R$ we get from combining Ohm's Law and the definition of electrical power. We set up the following integral to find the average power in the AC circuit resistor using this form

$$ P=\frac{1}{T}\int_0^Ti^2Rdt=\frac{R}{T}\int_0^Ti^2dt $$

The resistor is constant so I've moved it to the coefficient of the integral.

The DC circuit is a straightforward application of the power equation

$$ P=I_{eff}^2R $$

We set the two equal to each other to solve for $I_{eff}$

$$ I_{eff}^2R=\frac{R}{T}\int_0^Ti^2dt $$

The first thing I notice is that R cancels out. The value of $I_{eff}$ is not dependent on the resistor.

$$ I_{eff}^2=\frac{1}{T}\int_0^Ti^2dt $$

Solving for $I_{eff}$ is then as simple as calculating the square root of both sides.

$$ I_{eff}=\sqrt{\frac{1}{T}\int_0^Ti^2dt} $$

A similar path can be followed to show that

$$ V_{eff}=\sqrt{\frac{1}{T}\int_0^Tv^2dt} $$

Looking closely at the equation for $I_{eff}$ shows us where the term "RMS" came from. Inside the integral is the **square** of the current. The integral itself is finding the **mean** of that squared current. Lastly, the **root** covers the whole equation. This **root-mean-square** (RMS) formula can be applied to any signal.

### RMS Voltage and Current for Sinusoidal Signals

For the AC case we can find a more compact form that does not involve calculus. Given a current in the form of

$$ i(t)=I_p\cos(\omega t+\theta_i) $$

we can set up the integral to find the effective current (which will now be referred to as the RMS current)

$$ I_{RMS}=\sqrt{\frac{1}{T}\int_0^T\left[ I_p\cos(\omega t+\theta_i) \right]^2dt} $$

We can pull $I_p$, along with its exponent, out in front of the integral as in

$$ I_{RMS}=\sqrt{\frac{I_p^2}{T}\int_0^T\left[ \cos(\omega t+\theta_i) \right]^2dt} $$

and integrate

$$ I_{RMS}=\sqrt{\left.\frac{I_p^2}{T}\left[\frac{t}{2}+\frac{\sin(2\theta_i+2\omega t)}{4\omega}\right]\right|_0^T} $$

which reduces to

$$ I_{RMS}=\sqrt{\frac{I_p^2}{T}\left[\frac{\pi}{\omega}\right]} $$

Using the fact that $\omega$ is related to $T$ by $T=(2\pi)/\omega$ leads to

$$ I_{RMS}=\sqrt{\frac{I_p^2\pi}{T\omega}}=\sqrt{\frac{I_p^2\pi}{\frac{2\pi}{\omega}\omega}} $$

Canceling the $\omega$'s and the $\pi$'s

$$ I_{RMS}=\sqrt{\frac{I_p^2}{2}} $$

or the more common form

$$ I_{RMS}=\frac{I_p}{\sqrt{2}}\approx 0.707I_p $$

Similar analysis can be done for voltage with a similar result

$$ V_{RMS}=\frac{V_p}{\sqrt{2}}\approx 0.707V_p $$

It is also common to see the equations inverted to solve for the peak values

$$ I_{p}=I_{RMS}\sqrt{2}\approx 1.414I_{RMS} $$

or

$$ V_{p}=V_{RMS}\sqrt{2}\approx 1.414V_{RMS} $$

### Average Power using RMS Values

RMS values also tidy up the equation for average power. Split the 2 in the denominator into $\sqrt{2}\times\sqrt{2}$ and give one to the voltage and one to the current

$$ P=\frac{V_pI_p}{2}\cos(\theta_v-\theta_i)=\frac{V_p}{\sqrt{2}}\frac{I_p}{\sqrt{2}}\cos(\theta_v-\theta_i) $$

Each of these fractions is an RMS value, so

$$ P=V_{RMS}I_{RMS}\cos(\theta_v-\theta_i) $$

For a resistor the voltage and current are in phase and the cosine is 1. That leaves $P=V_{RMS}I_{RMS}$, which looks just like the DC equation. The other forms work too

$$ P=I_{RMS}^2R=\frac{V_{RMS}^2}{R} $$

```{admonition} Peak or RMS?
:class: warning
In the {ref}`content:chapter:phasors` chapter the magnitude of a phasor was the **peak** value. From here to the end of this chapter the magnitude is the **RMS** value. This is common when working with power because it removes the factor of $\frac{1}{2}$ from the equations. Impedances, phase angles and all of the analysis methods stay the same. When you read a problem, check which one is being used.
```

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='ac-power-example.svg') as d:
    d += (Vs := elm.SourceSin().up().label(['-', '$V$\n$120\\angle 0^\\circ$ V', '+'], loc='top'))
    d += (LineT := elm.Line().right())
    d += elm.CurrentLabelInline(direction='in', ofst=0).at(LineT).label('$I$')
    d += elm.Resistor().right().label('$R$\n$8~\\Omega$')
    d += elm.Inductor().down().label('$L$\n$j6~\\Omega$', loc='bottom')
    d += elm.Line().left().tox(Vs.start)
```

`````{admonition} Example
The supply in this circuit is $120~\text{V}$ RMS. Find the average power it delivers.

```{figure} ac-power-example.svg
---
height: 300px
name: ac-power-example
---
```

````{admonition} Solution
:class: tip, dropdown
The resistor and inductor are in series, so the load is

$$ Z=8+j6~\Omega=10\angle{36.9^\circ}~\Omega $$

Ohm's law gives the current

$$ I=\frac{V}{Z}=\frac{120\angle{0^\circ}~\text{V}}{10\angle{36.9^\circ}~\Omega}=12\angle{-36.9^\circ}~\text{A} $$

The voltage was given as an RMS value, so this current is an RMS value too. The average power is

$$ P=V_{RMS}I_{RMS}\cos(\theta_v-\theta_i)=(120~\text{V})(12~\text{A})\cos(0^\circ-(-36.9^\circ))=1152~\text{W} $$

We can check this. The resistor is the only component that dissipates power, so its power must be the same

$$ P=I_{RMS}^2R=(12~\text{A})^2(8~\Omega)=1152~\text{W} $$
````

`````

## Reactive Power

```{index} Reactive Power

```

The average power tells us how much power is dissipated. It says nothing about the power that is stored. A capacitor or inductor takes in energy during one part of the cycle and gives it all back during another. On average this adds up to nothing, but the current that carries the energy back and forth is real and the rest of the circuit has to handle it.

To see this, go back to the instantaneous power. Let $\theta=\theta_v-\theta_i$ be the angle between the voltage and the current. With a little trigonometry the instantaneous power can be split into two parts

$$ p(t)=V_{RMS}I_{RMS}\cos\theta\left[1+\cos(2\omega t+2\theta_i)\right]-V_{RMS}I_{RMS}\sin\theta\sin(2\omega t+2\theta_i) $$

The plot below shows the two parts for the circuit in the last example, at a frequency of $60~\text{Hz}$.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

t = np.linspace(0, 1/30, 1000)
w = 2*np.pi*60
theta_i = np.radians(-36.87)
fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, sharey=True, figsize=(10, 7))
for ax, power, average, color, name in (
        (ax1, 1152*(1 + np.cos(2*w*t + 2*theta_i)), 1152, 'g', 'Dissipated by $R$'),
        (ax2, -864*np.sin(2*w*t + 2*theta_i), 0, 'm', 'Stored and returned by $L$')):
    ax.plot(1000*t, power, color=color, linewidth=2)
    ax.fill_between(1000*t, power, color=color, alpha=0.15)
    ax.axhline(y=0, color='k', linewidth=1)
    ax.axhline(y=average, color='k', linewidth=1.5, linestyle='--')
    ax.text(1.01, average, f'Average: {average} W', transform=ax.get_yaxis_transform(),
            fontsize=16, va='center')
    ax.set_title(name, fontsize=16)
    ax.set_ylabel('Power (W)', fontsize=16)
    ax.grid(True)
    ax.tick_params(labelsize=14)
ax2.set_xlabel('Time (ms)', fontsize=16)
ax2.set_xlim(0, 1000/30)
fig.savefig('reactive-power-parts.svg', bbox_inches='tight')
plt.close(fig)
```

```{figure} reactive-power-parts.svg
---
height: 400px
name: reactive-power-parts
---
```

The first part is never negative. Its average is $V_{RMS}I_{RMS}\cos\theta$, which is the average power, $P$. In a series circuit like this one, it is the power dissipated by the resistor.

The second part is positive half of the time and negative the other half, so its average is zero. Here it is the power moving into the inductor and back out again. The size of this swing is called the **reactive power**

$$ Q=V_{RMS}I_{RMS}\sin(\theta_v-\theta_i) $$

Reactive power is not dissipated, so to avoid confusion we don't measure it in watts. The unit is the volt-ampere reactive (VAR).

Look at what happens for each of the passive components

| Component | $\theta_v-\theta_i$ | Average power, $P$ | Reactive power, $Q$ |
| :--- | :---: | :---: | :---: |
| Resistor | $0^\circ$ | $I_{RMS}^2R$ | $0$ |
| Inductor | $90^\circ$ | $0$ | $I_{RMS}^2\omega{L}$ |
| Capacitor | $-90^\circ$ | $0$ | $-\frac{I_{RMS}^2}{\omega{C}}$ |

The reactive power is positive for an inductor and negative for a capacitor. The sign doesn't mean that one of them is better than the other. When they share the same current, the inductor is taking in energy at the same time as the capacitor is giving it back. They can trade energy with each other instead of with the supply. We will make use of this later.

## Apparent Power and Power Factor

```{index} Apparent Power

```

```{index} Power Factor

```

Suppose you measure the RMS voltage and RMS current at a load with a meter and multiply them together. You get the **apparent power**

$$ |S|=V_{RMS}I_{RMS} $$

It is what the power *appears* to be if you ignore the phase angles. It is measured in volt-amperes (VA). The reason for the absolute value bars will be clear in the next section.

Apparent power is important because wires, transformers and generators have to be large enough for all of the current that flows through them, not just the part that delivers average power. That is why this kind of equipment is usually rated in VA instead of watts.

The **power factor** compares the average power to the apparent power

$$ pf=\frac{P}{|S|}=\frac{V_{RMS}I_{RMS}\cos(\theta_v-\theta_i)}{V_{RMS}I_{RMS}}=\cos(\theta_v-\theta_i) $$

It has no units. For a load made up of resistors, inductors and capacitors it is always between 0 and 1. A resistor has a power factor of 1. An inductor or capacitor by itself has a power factor of 0.

The cosine of a positive angle is the same as the cosine of a negative angle, so the number alone can't tell us which kind of load we have. We add a word to describe what the current is doing compared to the voltage

- **Lagging**: the current is behind the voltage. The angle $\theta_v-\theta_i$ is positive and the load is inductive.
- **Leading**: the current is ahead of the voltage. The angle $\theta_v-\theta_i$ is negative and the load is capacitive.

`````{admonition} Example
Find the apparent power and the power factor of the load in the [previous example](ac-power-example). How much current would a load with a power factor of 1 need for the same average power?

````{admonition} Solution
:class: tip, dropdown
We already know that the current is $12\angle{-36.9^\circ}~\text{A}$ and the average power is $1152~\text{W}$. The apparent power is

$$ |S|=V_{RMS}I_{RMS}=(120~\text{V})(12~\text{A})=1440~\text{VA} $$

and the power factor is

$$ pf=\frac{P}{|S|}=\frac{1152~\text{W}}{1440~\text{VA}}=0.8~\text{lagging} $$

It is lagging because the angle of the current, $-36.9^\circ$, is behind the angle of the voltage, $0^\circ$. This is what we expect from an inductive load.

With a power factor of 1 the average power is just $V_{RMS}I_{RMS}$, so the current would be

$$ I_{RMS}=\frac{P}{V_{RMS}}=\frac{1152~\text{W}}{120~\text{V}}=9.6~\text{A} $$

The supply and the wires have to carry $12~\text{A}$ to do a job that only needs $9.6~\text{A}$.
````

`````

## Complex Power

```{index} Complex Power

```

```{index} Power Triangle

```

We now have average power, reactive power, apparent power and power factor, each with its own equation. Complex numbers let us find all of them with one calculation.

Write the voltage and current as RMS phasors

$$ V=V_{RMS}\angle\theta_v\quad\text{and}\quad I=I_{RMS}\angle\theta_i $$

We need the *difference* between the two angles, but multiplying phasors adds the angles. To fix that, we change the sign of the angle of the current before multiplying. This is called the complex conjugate and is written $I^*$

$$ I^*=I_{RMS}\angle{-\theta_i} $$

In rectangular form, the conjugate changes the sign of the imaginary part.

The **complex power** is

$$ S=VI^*=V_{RMS}I_{RMS}\angle(\theta_v-\theta_i) $$

Converting this to rectangular form

$$ S=V_{RMS}I_{RMS}\cos(\theta_v-\theta_i)+jV_{RMS}I_{RMS}\sin(\theta_v-\theta_i) $$

These are the average power and the reactive power

$$ S=P+jQ $$

Everything we need is in this one number

- The real part is the average power, $P$.
- The imaginary part is the reactive power, $Q$.
- The magnitude is the apparent power, $|S|$.
- The cosine of the angle is the power factor.

Drawn on the complex plane, these make a right triangle called the **power triangle**.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

def power_triangle(file, P, Q, labels):
    """Draw P, Q and S as a triangle. The labels are for P, Q, S and the angle."""
    fig, ax = plt.subplots(figsize=(8, 6))
    size, side = np.hypot(P, Q), np.sign(Q)
    for start, end, color in (((0, 0), (P, 0), 'g'), ((P, 0), (P, Q), 'm'), ((0, 0), (P, Q), 'b')):
        ax.annotate('', xy=end, xytext=start,
                    arrowprops=dict(arrowstyle='-|>', color=color, linewidth=2.5,
                                    mutation_scale=20, shrinkA=0, shrinkB=0))
    angle = np.arctan2(Q, P)
    arc = np.linspace(0, angle, 50)
    ax.plot(0.22*size*np.cos(arc), 0.22*size*np.sin(arc), color='k', linewidth=1.2)
    ax.text(P/2, -0.05*side*size, labels[0], fontsize=18, ha='center', va='center')
    ax.text(P + 0.03*size, Q/2, labels[1], fontsize=18, ha='left', va='center')
    ax.text(P/2 - 0.03*size, Q/2 + 0.04*side*size, labels[2], fontsize=18, ha='right', va='center')
    ax.text(0.25*size*np.cos(angle/2), 0.25*size*np.sin(angle/2), labels[3], fontsize=18,
            ha='left', va='center')
    ax.set_xlim(-0.05*size, P + 0.45*size)
    ax.set_ylim(min(0, Q) - 0.1*size, max(0, Q) + 0.1*size)
    ax.set_aspect('equal')
    ax.axis('off')
    fig.savefig(file, bbox_inches='tight')
    plt.close(fig)


power_triangle('power-triangle.svg', 4, 3,
               ['$P$ (W)', '$Q$ (VAR)', '$|S|$ (VA)', r'$\theta_v-\theta_i$'])
```

```{figure} power-triangle.svg
---
height: 300px
name: power-triangle
---
```

Pythagoras' theorem connects the three sides

$$ |S|^2=P^2+Q^2 $$

The triangle points up for an inductive load, as shown here. For a capacitive load $Q$ is negative and the triangle points down.

If you know the impedance of a load you can also find its complex power from only the current or only the voltage. Substituting $V=IZ$ or $I=V/Z$ gives

$$ S=I_{RMS}^2Z=\frac{V_{RMS}^2}{Z^*} $$

Complex power has one more useful property: it is conserved. The complex power delivered by the supplies is equal to the sum of the complex powers of all of the loads. This is true however the loads are connected. Be careful not to add apparent powers, though. The magnitudes don't add up unless all of the angles are the same.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

power_triangle('power-triangle-lagging.svg', 1152, 864,
               ['$P=1152$ W', '$Q=864$ VAR', '$|S|=1440$ VA', r'$36.9^\circ$'])
power_triangle('power-triangle-leading.svg', 900, -793.7,
               ['$P=900$ W', '$Q=-794$ VAR', '$|S|=1200$ VA', r'$-41.4^\circ$'])
```

`````{admonition} Example
Find the complex power delivered by the supply in the [same circuit](ac-power-example). Then find the complex power of the resistor and of the inductor, and show that they add up to the same value.

````{admonition} Solution
:class: tip, dropdown
The current is $I=12\angle{-36.9^\circ}~\text{A}$, so its conjugate is $I^*=12\angle{36.9^\circ}~\text{A}$. The complex power is

$$ S=VI^*=(120\angle{0^\circ}~\text{V})(12\angle{36.9^\circ}~\text{A})=1440\angle{36.9^\circ}~\text{VA} $$

In rectangular form

$$ S=1152+j864~\text{VA} $$

We can read off all of the results at once: $P=1152~\text{W}$, $Q=864~\text{VAR}$, $|S|=1440~\text{VA}$ and $pf=\cos(36.9^\circ)=0.8$ lagging. The values of $P$, $|S|$ and the power factor match the ones we found earlier.

```{figure} power-triangle-lagging.svg
---
height: 300px
name: power-triangle-lagging
---
```

The same current flows through both components, so use $S=I_{RMS}^2Z$ for each one

$$ S_R=(12~\text{A})^2(8~\Omega)=1152~\text{VA} $$

$$ S_L=(12~\text{A})^2(j6~\Omega)=j864~\text{VA} $$

Adding them gives the complex power delivered by the supply

$$ S_R+S_L=1152+j864~\text{VA} $$
````

`````

`````{admonition} Example
A capacitive load is connected to a $240~\text{V}$ RMS supply. It draws $5~\text{A}$ RMS and dissipates $900~\text{W}$. Find its power factor, its reactive power and its impedance.

````{admonition} Solution
:class: tip, dropdown
Start with the apparent power

$$ |S|=V_{RMS}I_{RMS}=(240~\text{V})(5~\text{A})=1200~\text{VA} $$

The load is capacitive, so the power factor is leading

$$ pf=\frac{P}{|S|}=\frac{900~\text{W}}{1200~\text{VA}}=0.75~\text{leading} $$

Use Pythagoras' theorem to find the size of the reactive power

$$ |Q|=\sqrt{|S|^2-P^2}=\sqrt{1200^2-900^2}=794~\text{VAR} $$

The reactive power of a capacitive load is negative, so $Q=-794~\text{VAR}$ and the triangle points down

```{figure} power-triangle-leading.svg
---
height: 300px
name: power-triangle-leading
---
```

The complex power is

$$ S=900-j794~\text{VA} $$

Solve $S=I_{RMS}^2Z$ for the impedance

$$ Z=\frac{S}{I_{RMS}^2}=\frac{900-j794~\text{VA}}{(5~\text{A})^2}=36-j31.7~\Omega $$
````

`````
