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

(content:chapter:transients)=

# Transients in Capacitors and Inductors

```{code-cell} ipython3
:tags: [remove-input, remove-output]
:load: includes/python_imports.py
```

This chapter looks at four circuits: a capacitor and an inductor, each discharging and charging through a resistor. We solve each circuit twice. First, we solve the differential equation directly in the time domain. Later in the chapter, we solve the same four circuits using Laplace transforms. Both methods give the same answers, so you can use one to check the other.

We need one piece of notation before we start. The time $t=0^{-}$ is the instant just before $t=0$, while $t=0^{+}$ is the instant just after. The voltage across a capacitor can't jump, and neither can the current through an inductor, so

$$ v_C(0^{-})=v_C(0)=v_C(0^{+})\quad\text{and}\quad i_L(0^{-})=i_L(0)=i_L(0^{+}) $$

You will see both $v_C(0)$ and $v_C(0^{-})$ below. They are the same value.

## Capacitors: A First Step

### Discharging Capacitor

```{index} RC Circuit

```

Consider a capacitor with an initial voltage of $v_C(0^{-})$. At $t=0$ it is connected to a resistor and begins to discharge. The circuit for $t\geq 0$ is shown here.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='capacitor-discharging.svg') as d:
    d += (C := elm.Capacitor().up().label('$C$', loc='bottom').label(('-','$v_C(t)$','+'), loc='top'))
    d += (LineT := elm.Line().right())
    d += (R := elm.Resistor().down().label('$R$', loc='bottom'))
    d += (LineB := elm.Line().left().tox(C.start))
    d += elm.CurrentLabelInline(direction='out').at(C).label('$i_C(t)$', loc='bottom')
    d += elm.CurrentLabelInline(direction='in').at(R).label('$i_R(t)$', loc='bottom')
```

```{figure} capacitor-discharging.svg
---
height: 300px
name: capacitor-discharging
---
```

We start with KCL at the top node and solve for $v_C(t)$.

$$ -i_C(t)-i_R(t)=0 $$

Multiplying by $-1$:

$$ i_C(t)+i_R(t)=0 $$

We know that the capacitor current is $C \frac{dv_C}{dt}$:

$$ i_C(t)=C\frac{dv_C(t)}{dt} $$

The resistor has the same voltage across it as the capacitor, so Ohm's law gives us its current:

$$ i_R(t)=\frac{v_C(t)}{R} $$

Substituting both currents into the KCL equation:

$$ C\frac{dv_C(t)}{dt}+\frac{v_C(t)}{R}=0 $$

Multiplying by $R$:

$$ RC\frac{dv_C(t)}{dt}+v_C(t)=0 $$

Now we get everything with $v_C(t)$ on one side and everything with $t$ on the other. This is called separating the variables:

$$ RC\frac{dv_C(t)}{dt}=-v_C(t) $$

$$ RCdv_C(t)=-v_C(t)dt $$

$$ \frac{1}{v_C(t)}dv_C(t)=\frac{-1}{RC}dt $$

Integrating both sides, from the start at $t=0$ up to some later time $t$. We use $\mathcal{T}$ inside the integrals because $t$ is already the upper limit.

$$ \int_{v_C(0)}^{v_C(t)}\frac{1}{v_C(\mathcal{T})}dv_C(\mathcal{T})=\int_{0}^{t}\frac{-1}{RC}d\mathcal{T} $$

$$ \left.\ln~v_C(\mathcal{T})\right|_{v_C(0)}^{v_C(t)}=\left.\frac{-1}{RC}\mathcal{T}\right|_{0}^{t} $$

Substituting the limits:

$$ \ln~v_C(t)-\ln~v_C(0)=\frac{-t}{RC}-\frac{-0}{RC} $$

The difference of two logarithms is the logarithm of a fraction:

$$ \ln~\frac{v_C(t)}{v_C(0)}=\frac{-t}{RC} $$

Taking the exponential of both sides removes the logarithm:

$$ \mathrm{e}^{\ln~\frac{v_C(t)}{v_C(0)}}=\mathrm{e}^{\frac{-t}{RC}} $$

$$ \frac{v_C(t)}{v_C(0)}=\mathrm{e}^{\frac{-t}{RC}} $$

Multiplying by $v_C(0)$, which is the same as $v_C(0^{-})$, gives us the answer:

$$ v_C(t)=v_C(0^{-})\mathrm{e}^{\frac{-t}{RC}} $$

The voltage starts at $v_C(0^{-})$ and decays to zero. From here on we write $\exp(x)$ instead of $\mathrm{e}^{x}$ because it is easier to read when the exponent is a fraction.

### Charging Capacitor

```{index} RC Circuit

```

Now consider a capacitor, again with an initial voltage of $v_C(0^{-})$, that is connected to a voltage supply through a resistor at $t=0$. The circuit for $t\geq 0$ is shown here.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='capacitor-charging.svg') as d:
    d += (Vs := elm.Battery().up().label('$V_S$', loc='top').reverse())
    d += (R := elm.Resistor().right().label('$R$', loc='top'))
    d += (C := elm.Capacitor().down().label('$C$', loc='top').label(('+','$v_C(t)$','-'), loc='bottom'))
    d += (LineB := elm.Line().left().tox(Vs.start))
    d += elm.CurrentLabelInline(direction='in').at(R).label('$i_R(t)$')
    d += elm.CurrentLabelInline(direction='in').at(C).label('$i_C(t)$', loc='top')
```

```{figure} capacitor-charging.svg
---
height: 300px
name: capacitor-charging
---
```

We start with KCL at the node between the resistor and capacitor and solve for $v_C(t)$.

$$ i_R(t)-i_C(t)=0 $$

The capacitor current is

$$ i_C(t)=C\frac{dv_C(t)}{dt} $$

The resistor is connected between the supply and the capacitor, so the voltage across it is $V_S-v_C(t)$:

$$ i_R(t)=\frac{V_S-v_C(t)}{R} $$

Substituting both currents into the KCL equation:

$$ \frac{V_S-v_C(t)}{R}-C\frac{dv_C(t)}{dt}=0 $$

Multiplying by $R$:

$$ V_S-v_C(t)-RC\frac{dv_C(t)}{dt}=0 $$

Getting the derivative by itself:

$$ -RC\frac{dv_C(t)}{dt}=v_C(t)-V_S $$

$$ \frac{dv_C(t)}{dt}=\frac{v_C(t)-V_S}{-RC} $$

We separate the variables just as we did for the discharging capacitor:

$$ dv_C(t)=\frac{(v_C(t)-V_S)dt}{-RC} $$

Integrating both sides:

$$ \int_{v_C(0)}^{v_C(t)}\frac{1}{(v_C(\mathcal{T})-V_S)}dv_C(\mathcal{T})=\int_{0}^{t}\frac{-1}{RC}d\mathcal{T} $$

$$ \left.\ln~\left[v_C(\mathcal{T})-V_S\right]\right|_{v_C(0)}^{v_C(t)}=\left.\frac{-1}{RC}\mathcal{T}\right|_{0}^{t} $$

Substituting the limits:

$$ \ln~\left[v_C(t)-V_S\right]-\ln~\left[v_C(0)-V_S\right]=\frac{-t}{RC}-\frac{-0}{RC} $$

Combining the logarithms. The voltage moves towards $V_S$ but never passes it, so the top and bottom of the fraction have the same sign and the fraction is positive:

$$ \ln~\frac{v_C(t)-V_S}{v_C(0)-V_S}=\frac{-t}{RC} $$

Taking the exponential of both sides:

$$ \exp\left(\ln~\frac{v_C(t)-V_S}{v_C(0)-V_S}\right)=\exp\left(\frac{-t}{RC}\right) $$

$$ \frac{v_C(t)-V_S}{v_C(0)-V_S}=\exp\left(\frac{-t}{RC}\right) $$

Getting $v_C(t)$ by itself:

$$ v_C(t)-V_S=(v_C(0)-V_S)\exp\left(\frac{-t}{RC}\right) $$

$$ v_C(t)=V_S+(v_C(0)-V_S)\exp\left(\frac{-t}{RC}\right) $$

Check that this makes sense. At $t=0$ the exponential is 1 and we are left with $v_C(0)$. After a long time the exponential is 0 and the capacitor has charged to $V_S$. If we set $V_S=0$ we get the discharging capacitor back again.

## Inductors: A First Step

### Discharging Inductor

```{index} RL Circuit

```

Consider an inductor with an initial current of $i_L(0^{-})$. At $t=0$ it is connected to a resistor and begins to discharge. The circuit for $t\geq 0$ is shown here.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='inductor-discharging.svg') as d:
    d += (L := elm.Inductor().up().label('$L$', loc='bottom').label(('+','$v_L(t)$','-'), loc='top'))
    d += (LineT := elm.Line().right())
    d += (R := elm.Resistor().down().label('$R$', loc='top').label(('+','$v_R(t)$','-'), loc='bottom'))
    d += (LineB := elm.Line().left().tox(L.start))
    d += elm.CurrentLabelInline(direction='in').at(LineT).label('$i_L(t)$')
```

```{figure} inductor-discharging.svg
---
height: 300px
name: inductor-discharging
---
```

We start with KVL around the loop and solve for $i_L(t)$.

$$ -v_L(t)-v_R(t)=0 $$

Multiplying by $-1$:

$$ v_L(t)+v_R(t)=0 $$

The inductor voltage is

$$ v_L(t)=L\frac{di_L(t)}{dt} $$

The same current flows through the resistor, so Ohm's law gives us

$$ v_R(t)=Ri_L(t) $$

Substituting both voltages into the KVL equation:

$$ L\frac{di_L(t)}{dt}+Ri_L(t)=0 $$

Dividing by $R$:

$$ \frac{L}{R}\frac{di_L(t)}{dt}+i_L(t)=0 $$

This has the same form as the equation for the discharging capacitor, with $\frac{L}{R}$ in place of $RC$. The steps are the same too. First, we separate the variables:

$$ \frac{L}{R}\frac{di_L(t)}{dt}=-i_L(t) $$

$$ \frac{L}{R}di_L(t)=-i_L(t)dt $$

$$ \frac{1}{i_L(t)}di_L(t)=\frac{-1}{\frac{L}{R}}dt $$

Integrating both sides:

$$ \int_{i_L(0)}^{i_L(t)}\frac{1}{i_L(\mathcal{T})}di_L(\mathcal{T})=\int_{0}^{t}\frac{-1}{\frac{L}{R}}d\mathcal{T} $$

$$ \left.\ln~i_L(\mathcal{T})\right|_{i_L(0)}^{i_L(t)}=\left.\frac{-1}{\frac{L}{R}}\mathcal{T}\right|_{0}^{t} $$

Substituting the limits:

$$ \ln~i_L(t)-\ln~i_L(0)=\frac{-t}{\frac{L}{R}}-\frac{-0}{\frac{L}{R}} $$

Combining the logarithms:

$$ \ln~\frac{i_L(t)}{i_L(0)}=\frac{-t}{\frac{L}{R}} $$

Taking the exponential of both sides:

$$ \exp\left({\ln~\frac{i_L(t)}{i_L(0)}}\right)=\exp\left({\frac{-t}{\frac{L}{R}}}\right) $$

$$ {\frac{i_L(t)}{i_L(0)}}=\exp\left({\frac{-t}{\frac{L}{R}}}\right) $$

Multiplying by $i_L(0)$:

$$ i_L(t)=i_L(0)\exp\left({\frac{-t}{\frac{L}{R}}}\right) $$

The current starts at $i_L(0)$ and decays to zero.

### Charging Inductor

```{index} RL Circuit

```

Now consider an inductor, again with an initial current of $i_L(0^{-})$, that is connected to a voltage supply through a resistor at $t=0$. The circuit for $t\geq 0$ is shown here.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='inductor-charging.svg') as d:
    d += (Vs := elm.Battery().up().label('$V_S$', loc='top').reverse())
    d += (R := elm.Resistor().right().label('$R$', loc='bottom').label(('+','$v_R(t)$','-'), loc='top'))
    d += (L := elm.Inductor().down().label('$L$', loc='top').label(('+','$v_L(t)$','-'), loc='bottom'))
    d += (LineB := elm.Line().left().tox(Vs.start))
    d += elm.CurrentLabelInline(direction='in').at(L).label('$i_L(t)$', loc='top')
```

```{figure} inductor-charging.svg
---
height: 300px
name: inductor-charging
---
```

We start with KVL around the loop and solve for $i_L(t)$.

$$ V_S-v_R(t)-v_L(t)=0 $$

The equations for the two voltages are the same as before:

$$ v_L(t)=L\frac{di_L(t)}{dt} $$

$$ v_R(t)=Ri_L(t) $$

Substituting both voltages into the KVL equation:

$$ V_S-Ri_L(t)-L\frac{di_L(t)}{dt}=0 $$

Dividing by $R$:

$$ \frac{V_S}{R}-i_L(t)-\frac{L}{R}\frac{di_L(t)}{dt}=0 $$

Getting the derivative by itself:

$$ -\frac{L}{R}\frac{di_L(t)}{dt}=i_L(t)-\frac{V_S}{R} $$

Separating the variables and integrating both sides:

$$ \int_{i_L(0)}^{i_L(t)}\frac{1}{i_L(\mathcal{T})-\frac{V_S}{R}}di_L(\mathcal{T})=\int_{0}^{t}\frac{-1}{\frac{L}{R}}d\mathcal{T} $$

$$ \left.\ln~\left[i_L(\mathcal{T})-\frac{V_S}{R}\right]\right|_{i_L(0)}^{i_L(t)}=\left.\frac{-1}{\frac{L}{R}}\mathcal{T}\right|_{0}^{t} $$

Substituting the limits:

$$ \ln~\left[i_L(t)-\frac{V_S}{R}\right]-\ln~\left[i_L(0)-\frac{V_S}{R}\right]=\frac{-t}{\frac{L}{R}}-\frac{-0}{\frac{L}{R}} $$

Combining the logarithms:

$$ \ln~\left[\frac{i_L(t)-\frac{V_S}{R}}{i_L(0)-\frac{V_S}{R}}\right]=\frac{-t}{\frac{L}{R}} $$

Taking the exponential of both sides:

$$ \exp\left(\ln~\left[\frac{i_L(t)-\frac{V_S}{R}}{i_L(0)-\frac{V_S}{R}}\right]\right)=\exp\left(\frac{-t}{\frac{L}{R}}\right) $$

$$ \frac{i_L(t)-\frac{V_S}{R}}{i_L(0)-\frac{V_S}{R}}=\exp\left(\frac{-t}{\frac{L}{R}}\right) $$

Getting $i_L(t)$ by itself:

$$ i_L(t)-\frac{V_S}{R}=\left(i_L(0)-\frac{V_S}{R}\right)\exp\left(\frac{-t}{\frac{L}{R}}\right) $$

$$ i_L(t)=\frac{V_S}{R}+\left(i_L(0)-\frac{V_S}{R}\right)\exp\left(\frac{-t}{\frac{L}{R}}\right) $$

After a long time the current is $\frac{V_S}{R}$. The current has stopped changing, so there is no voltage across the inductor and it acts like a short.

## The Time Constant

```{index} Time Constant

```

All four of the solutions above contain the same exponential term. We can write that term as

$$ \exp\left(\frac{-t}{\tau}\right) $$

where $\tau$ is called the **time constant**. Comparing this to the solutions above, the time constant for a circuit with a resistor and a capacitor is

$$ \tau=RC $$

and for a circuit with a resistor and an inductor it is

$$ \tau=\frac{L}{R} $$

In both cases $\tau$ has units of seconds. For example, a $1~\text{k}\Omega$ resistor and a $1~\text{µF}$ capacitor have a time constant of

$$ \tau=RC=(1~\text{k}\Omega)(1~\text{µF})=1~\text{ms} $$

The time constant tells us how quickly the circuit responds. A larger time constant means a slower response. Notice that a larger resistance slows down the capacitor circuit but speeds up the inductor circuit.

The figure below shows a capacitor discharging from an initial voltage of $V_0$ and a capacitor charging from $0~\text{V}$ to $V_S$. Time is shown in multiples of $\tau$ so the plot applies to any values of $R$ and $C$. The current in an inductor follows the same curves.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

import numpy as np
from matplotlib import pyplot as plt

x = np.linspace(0, 5, 500)
fig, (ax1, ax2) = plt.subplots(1, 2, sharey=True, figsize=(12, 5))
ax1.plot(x, 100*np.exp(-x), color='b', linewidth=2)
ax1.plot([0, 1, 1], [36.8, 36.8, 0], color='k', linestyle='--', linewidth=1)
ax1.plot(1, 36.8, 'ko')
ax1.annotate('36.8%', (1, 36.8), xytext=(1.15, 40), fontsize=16)
ax1.set_title('Discharging', fontsize=18)
ax1.set_ylabel('Percent of $V_0$ or $V_S$', fontsize=16)
ax2.plot(x, 100*(1 - np.exp(-x)), color='r', linewidth=2)
ax2.plot([0, 1, 1], [63.2, 63.2, 0], color='k', linestyle='--', linewidth=1)
ax2.plot(1, 63.2, 'ko')
ax2.annotate('63.2%', (1, 63.2), xytext=(1.15, 56), fontsize=16)
ax2.set_title('Charging', fontsize=18)
for ax in (ax1, ax2):
    ax.grid(True)
    ax.set_xlim(0, 5)
    ax.set_ylim(0, 105)
    ax.set_xticks(range(6), ['0', r'$\tau$', r'$2\tau$', r'$3\tau$', r'$4\tau$', r'$5\tau$'])
    ax.set_xlabel('Time', fontsize=16)
    ax.tick_params(labelsize=14)
fig.savefig('time-constant.svg', bbox_inches='tight')
plt.close(fig)
```

```{figure} time-constant.svg
---
height: 300px
name: time-constant
---
```

The table below lists the values at each multiple of $\tau$.

| Time | Discharging, percent of $V_0$ | Charging, percent of $V_S$ |
| :---: | :---: | :---: |
| $\tau$ | 36.8% | 63.2% |
| $2\tau$ | 13.5% | 86.5% |
| $3\tau$ | 5.0% | 95.0% |
| $4\tau$ | 1.8% | 98.2% |
| $5\tau$ | 0.7% | 99.3% |

The exponential never quite reaches its final value, but after $5\tau$ it is within 1%. We usually consider the transient to be over at that point.

## Examples with Numbers

Each of these examples uses one of the four solutions above. Start with the time constant and the initial value, and then put them into the solution for that circuit.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='example-capacitor-discharging.svg') as d:
    d += (C := elm.Capacitor().up().label('10 µF', loc='bottom').label(('-','$v_C(t)$','+'), loc='top'))
    d += (LineT := elm.Line().right())
    d += (R := elm.Resistor().down().label('20 kΩ', loc='bottom'))
    d += (LineB := elm.Line().left().tox(C.start))
```

`````{admonition} Example
:name: ex:capacitor-discharging

A $10~\text{µF}$ capacitor is charged to $9~\text{V}$. At $t=0$ it is connected to a $20~\text{k}\Omega$ resistor.

1. Find $v_C(t)$ for $t\geq 0$.
1. Find the voltage at $t=0.5~\text{s}$.
1. When does the voltage reach $3~\text{V}$?

```{figure} example-capacitor-discharging.svg
---
height: 300px
name: example-capacitor-discharging
---
```

````{admonition} Solution
:class: tip, dropdown

**Find $v_C(t)$**

The time constant is

$$ \tau=RC=(20~\text{k}\Omega)(10~\text{µF})=0.2~\text{s} $$

The initial voltage is $v_C(0^{-})=9~\text{V}$. There is no supply, so this is the discharging capacitor

$$ v_C(t)=9\exp\left(\frac{-t}{0.2~\text{s}}\right)~\text{V} $$

**Find the voltage at $0.5~\text{s}$**

$$ v_C(0.5~\text{s})=9\exp\left(\frac{-0.5}{0.2}\right)=9\exp(-2.5)=0.739~\text{V} $$

**Find when the voltage reaches $3~\text{V}$**

This time we know the voltage and have to solve for $t$

$$ 3=9\exp\left(\frac{-t}{0.2~\text{s}}\right) $$

$$ \ln\left(\frac{3}{9}\right)=\frac{-t}{0.2~\text{s}} $$

$$ t=-(0.2~\text{s})\ln\left(\frac{1}{3}\right)=0.220~\text{s} $$

This is a little more than one time constant. That agrees with the table above, where the voltage has dropped to 36.8% of its initial value after one time constant.
````

`````

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='example-capacitor-charging.svg') as d:
    d += (Vs := elm.Battery().up().label('10 V', loc='top').reverse())
    d += (R := elm.Resistor().right().label('1 kΩ', loc='top'))
    d += (C := elm.Capacitor().down().label('1 µF', loc='top').label(('+','$v_C(t)$','-'), loc='bottom'))
    d += (LineB := elm.Line().left().tox(Vs.start))
    d += elm.CurrentLabelInline(direction='in').at(R).label('$i_R(t)$')
```

`````{admonition} Example
:name: ex:capacitor-charging

A $1~\text{µF}$ capacitor already has $2~\text{V}$ across it. At $t=0$ it is connected to a $10~\text{V}$ supply through a $1~\text{k}\Omega$ resistor.

1. Find $v_C(t)$ for $t\geq 0$.
1. Find the voltage at $t=2~\text{ms}$.
1. Find the current just after the supply is connected.

```{figure} example-capacitor-charging.svg
---
height: 300px
name: example-capacitor-charging
---
```

````{admonition} Solution
:class: tip, dropdown

**Find $v_C(t)$**

The time constant is

$$ \tau=RC=(1~\text{k}\Omega)(1~\text{µF})=1~\text{ms} $$

The capacitor starts at $2~\text{V}$ and charges towards the supply voltage of $10~\text{V}$

$$ v_C(t)=V_S+(v_C(0)-V_S)\exp\left(\frac{-t}{\tau}\right) $$

$$ v_C(t)=10+(2-10)\exp\left(\frac{-t}{1~\text{ms}}\right)=10-8\exp\left(\frac{-t}{1~\text{ms}}\right)~\text{V} $$

**Find the voltage at $2~\text{ms}$**

$$ v_C(2~\text{ms})=10-8\exp(-2)=8.92~\text{V} $$

**Find the initial current**

The capacitor voltage can't jump, so it is still $2~\text{V}$ just after the supply is connected. The rest of the supply voltage is across the resistor

$$ i_R(0^{+})=\frac{10~\text{V}-2~\text{V}}{1~\text{k}\Omega}=8~\text{mA} $$

The current *does* jump. It was zero before the supply was connected.
````

`````

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='example-inductor-discharging.svg') as d:
    d += (L := elm.Inductor().up().label('10 mH', loc='bottom').label(('+','$v_L(t)$','-'), loc='top'))
    d += (LineT := elm.Line().right())
    d += (R := elm.Resistor().down().label('20 Ω', loc='top').label(('+','$v_R(t)$','-'), loc='bottom'))
    d += (LineB := elm.Line().left().tox(L.start))
    d += elm.CurrentLabelInline(direction='in').at(LineT).label('$i_L(t)$')
```

`````{admonition} Example
:name: ex:inductor-discharging

A $10~\text{mH}$ inductor has a current of $2~\text{A}$ flowing through it. At $t=0$ it is connected to a $20~\Omega$ resistor.

1. Find $i_L(t)$ for $t\geq 0$.
1. Find the current at $t=1~\text{ms}$.
1. Find the inductor voltage just after $t=0$.

```{figure} example-inductor-discharging.svg
---
height: 300px
name: example-inductor-discharging
---
```

````{admonition} Solution
:class: tip, dropdown

**Find $i_L(t)$**

The time constant is

$$ \tau=\frac{L}{R}=\frac{10~\text{mH}}{20~\Omega}=0.5~\text{ms} $$

The initial current is $2~\text{A}$ and there is no supply

$$ i_L(t)=2\exp\left(\frac{-t}{0.5~\text{ms}}\right)~\text{A} $$

**Find the current at $1~\text{ms}$**

This is two time constants

$$ i_L(1~\text{ms})=2\exp\left(\frac{-1}{0.5}\right)=2\exp(-2)=271~\text{mA} $$

**Find the initial inductor voltage**

The inductor current can't jump, so all $2~\text{A}$ flows through the resistor

$$ v_R(0^{+})=(20~\Omega)(2~\text{A})=40~\text{V} $$

The KVL equation for this circuit tells us that the two voltages add up to zero

$$ v_L(0^{+})=-v_R(0^{+})=-40~\text{V} $$

There is no supply in this circuit, but we still get $40~\text{V}$. A larger resistor would give an even larger voltage. This is why opening a switch in series with an inductor can cause a spark.
````

`````

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='example-inductor-charging.svg') as d:
    d += (Vs := elm.Battery().up().label('12 V', loc='top').reverse())
    d += (R := elm.Resistor().right().label('6 Ω', loc='bottom').label(('+','$v_R(t)$','-'), loc='top'))
    d += (L := elm.Inductor().down().label('30 mH', loc='top').label(('+','$v_L(t)$','-'), loc='bottom'))
    d += (LineB := elm.Line().left().tox(Vs.start))
    d += elm.CurrentLabelInline(direction='in').at(L).label('$i_L(t)$', loc='top')
```

`````{admonition} Example
:name: ex:inductor-charging

A $30~\text{mH}$ inductor has no current flowing through it. At $t=0$ it is connected to a $12~\text{V}$ supply through a $6~\Omega$ resistor.

1. Find $i_L(t)$ for $t\geq 0$.
1. When does the current reach $1.5~\text{A}$?
1. About how long does it take for the transient to be over?

```{figure} example-inductor-charging.svg
---
height: 300px
name: example-inductor-charging
---
```

````{admonition} Solution
:class: tip, dropdown

**Find $i_L(t)$**

The time constant is

$$ \tau=\frac{L}{R}=\frac{30~\text{mH}}{6~\Omega}=5~\text{ms} $$

The initial current is $0~\text{A}$ and the final current is

$$ \frac{V_S}{R}=\frac{12~\text{V}}{6~\Omega}=2~\text{A} $$

Putting these into the solution for the charging inductor

$$ i_L(t)=2+(0-2)\exp\left(\frac{-t}{5~\text{ms}}\right)=2-2\exp\left(\frac{-t}{5~\text{ms}}\right)~\text{A} $$

**Find when the current reaches $1.5~\text{A}$**

$$ 1.5=2-2\exp\left(\frac{-t}{5~\text{ms}}\right) $$

$$ \exp\left(\frac{-t}{5~\text{ms}}\right)=\frac{2-1.5}{2}=0.25 $$

$$ t=-(5~\text{ms})\ln(0.25)=6.93~\text{ms} $$

**Find when the transient is over**

We consider the transient to be over after five time constants

$$ 5\tau=5(5~\text{ms})=25~\text{ms} $$

At that point the current is within 1% of $2~\text{A}$.
````

`````

## Alternative Solutions using Laplace Transforms

In this section we solve the same four circuits again, this time using Laplace transforms. The Laplace transform turns each differential equation into an algebraic equation, which we can solve by rearranging. We then transform the result back to the time domain. The answers are the same as before.

Before we start, we review the Laplace transform properties and the partial fraction expansion that we need.

### Brief Laplace Transform Review

```{index} Laplace Transform

```

This section covers the Laplace Transform properties and pairs necessary to solve the problems presented here. This is not intended to be a thorough review of Laplace Transforms in general or their derivation.

Given a time-domain function

$$ x(t) $$

we can transform it to the Laplace or s-domain

$$ \mathcal{L}\left[x(t)\right]=X(s) $$

The Laplace transform is linear and so satisfies the superposition principle:

$$ \mathcal{L}\left[a_1x_1(t)+a_2x_2(t)\right]=a_1\mathcal{L}\left[x_1(t)\right]+a_2\mathcal{L}\left[x_2(t)\right]=a_1X_1(s)+a_2X_2(s) $$

The superposition principle means two things are true: the transform satisfies **additivity**:

$$ \mathcal{L}\left[x_1(t)+x_2(t)\right]=\mathcal{L}\left[x_1(t)\right]+\mathcal{L}\left[x_2(t)\right]=X_1(s)+X_2(s) $$

and the transform satisfies **homogeneity**:

$$ \mathcal{L}\left[a_1x_1(t)\right]=a_1\mathcal{L}\left[x_1(t)\right]=a_1X_1(s)$$

Differentiating a function can be performed in both the time and Laplace-domain

$$ \mathcal{L}\left[\frac{dx(t)}{dt}\right]=sX(s)-x(0^{-}) $$

Note the initial condition $x(0^{-})$ in the Laplace-domain.

Integrating a function can be performed in both the time and Laplace-domain

$$ \mathcal{L}\left[\int_{0^{-}}^{t}x(\mathcal{T})d\mathcal{T}\right]=\frac{X(s)}{s} $$

There is no initial condition here because the integral starts from zero.

Using the properties reviewed above only two transform pairs are needed here, both for $t\geq 0$. First,

$$ \mathcal{L}\left[1\right]=\frac{1}{s} $$

and,

$$ \mathcal{L}\left[\exp(-\alpha{t})\right]=\frac{1}{s+\alpha} $$

These are summarized in the tables below.

| Property | Description |
| :--- | :--- |
| Linearity | $\mathcal{L}\left[a_1x_1(t)+a_2x_2(t)\right]=a_1X_1(s)+a_2X_2(s)$ |
| Additivity | $\mathcal{L}\left[x_1(t)+x_2(t)\right]=X_1(s)+X_2(s)$ |
| Homogeneity | $\mathcal{L}\left[a_1x_1(t)\right]=a_1X_1(s)$ |
| Differentiation | $\mathcal{L}\left[\frac{dx(t)}{dt}\right]=sX(s)-x(0^{-})$ |
| Integration | $\mathcal{L}\left[\int_{0^{-}}^{t}x(\mathcal{T})d\mathcal{T}\right]=\frac{X(s)}{s}$ |

| Time-domain, $x(t)$ | S-domain, $X(s)$ |
| :---: | :---: |
| $1$ | $\frac{1}{s}$ |
| $\exp(-\alpha{t})$ | $\frac{1}{s+\alpha}$ |

### Brief Partial Fraction Expansion Review

```{index} Partial Fraction Expansion

```

This section covers partial fraction expansion as it will be performed here. This is not intended to be a thorough review.

Given a function over a polynomial, the fraction may be expanded into the form

$$ \frac{X(s)}{(s+a)(s+b)}=\frac{A}{s+a}+\frac{B}{s+b} $$

with

$$ A=\left.\frac{X(s)}{s+b}\right|_{s=-a}\quad\text{and}\quad B=\left.\frac{X(s)}{s+a}\right|_{s=-b} $$

Here are two examples worked in different ways. I don't always remember how to use the formulas shown above as I will demonstrate in the first example. I can always remember how to derive it as I will show you in the second example.

`````{admonition} Example

Expand

$$ F(s)=\frac{2s}{s^2+4s+3} $$

````{admonition} Solution
:class: tip, dropdown

$$ F(s)=\frac{A}{s+3}+\frac{B}{s+1} $$

$$ A=\left.\frac{2s}{s+1}\right|_{s=-3}=\frac{-6}{-2}=3 $$

$$ B=\left.\frac{2s}{s+3}\right|_{s=-1}=\frac{-2}{2}=-1 $$

$$ F(s)=\frac{3}{s+3}+\frac{-1}{s+1} $$

````

`````

`````{admonition} Example

Expand

$$ F(s)=\frac{1}{s^2+2s-3} $$

````{admonition} Solution
:class: tip, dropdown

$$ \frac{1}{s^2+2s-3}=\frac{A}{s+3}+\frac{B}{s-1} $$

$$ \frac{1}{s^2+2s-3}=\frac{A(s-1)}{(s+3)(s-1)}+\frac{B(s+3)}{(s-1)(s+3)} $$

$$ \frac{1}{s^2+2s-3}=\frac{A(s-1)+B(s+3)}{(s+3)(s-1)} $$

$$ \frac{1}{s^2+2s-3}=\frac{A(s-1)+B(s+3)}{s^2+2s-3} $$

$$ 1=A(s-1)+B(s+3) $$

when $s=1$

$$ 1=A((1)-1)+B((1)+3)=A(0)+B(4) $$

$$ 1=4B $$

$$ B=\frac{1}{4}=0.25 $$

when $s=-3$

$$ 1=A((-3)-1)+B((-3)+3)=A(-4)+B(0) $$

$$ 1=-4A $$

$$ A=-\frac{1}{4} $$

so,

$$ F(s)=\frac{-0.25}{s+3}+\frac{0.25}{s-1} $$

````

`````

### Discharging Capacitor using Laplace Transforms

```{index} RC Circuit

```

This is the same circuit as in {numref}`capacitor-discharging`, repeated here for convenience.

```{figure} capacitor-discharging.svg
---
height: 300px
name: capacitor-discharging-laplace
---
```

We start with KCL at the top node and use the Laplace Transform to solve for $v_C(t)$.

$$ -i_C(t)-i_R(t)=0 $$

$$ i_C(t)+i_R(t)=0 $$

The differential equation comes from the same steps as before:

$$ i_C(t)=C\frac{dv_C(t)}{dt} $$

$$ i_R(t)=\frac{v_C(t)}{R} $$

$$ C\frac{dv_C(t)}{dt}+\frac{v_C(t)}{R}=0 $$

Dividing by $C$ leaves the derivative by itself:

$$ \frac{dv_C(t)}{dt}+\frac{1}{RC}v_C(t)=0 $$

Now, instead of integrating, take the Laplace transform of both sides:

$$ \mathcal{L}\left[\frac{dv_C(t)}{dt}+\frac{1}{RC}v_C(t)\right]=\mathcal{L}\left[0\right] $$

The differentiation property brings in the initial condition:

$$ sV_C(s)-v_C(0^{-})+\frac{V_C(s)}{RC}=0 $$

There are no derivatives left. We can solve for $V_C(s)$ with algebra. First, move the initial condition to the other side:

$$ sV_C(s)+\frac{V_C(s)}{RC}=v_C(0^{-}) $$

Factoring out $V_C(s)$:

$$ V_C(s)\left[s+\frac{1}{RC}\right]=v_C(0^{-}) $$

Dividing:

$$ V_C(s)=\frac{v_C(0^{-})}{s+\frac{1}{RC}} $$

Transforming back to the time domain:

$$ \mathcal{L}^{-1}\left[V_C(s)\right]=\mathcal{L}^{-1}\left[\frac{v_C(0^{-})}{s+\frac{1}{RC}}\right] $$

The initial condition is a constant, and the rest matches the pair for $\exp(-\alpha{t})$ with $\alpha=\frac{1}{RC}$:

$$ v_C(t)=v_C(0^{-})\exp\left(\frac{-t}{RC}\right) $$

### Charging Capacitor using Laplace Transforms

```{index} RC Circuit

```

This is the same circuit as in {numref}`capacitor-charging`, repeated here for convenience.

```{figure} capacitor-charging.svg
---
height: 300px
name: capacitor-charging-laplace
---
```

We start with KCL at the node between the resistor and capacitor and use the Laplace Transform to solve for $v_C(t)$.

$$ i_R(t)-i_C(t)=0 $$

The differential equation comes from the same steps as before:

$$ i_C(t)=C\frac{dv_C(t)}{dt} $$

$$ i_R(t)=\frac{V_S-v_C(t)}{R} $$

$$ \frac{V_S-v_C(t)}{R}-C\frac{dv_C(t)}{dt}=0 $$

Dividing by $C$:

$$ \frac{V_S}{RC}-\frac{v_C(t)}{RC}-\frac{dv_C(t)}{dt}=0 $$

Taking the Laplace transform of both sides:

$$ \mathcal{L}\left[\frac{V_S}{RC}-\frac{v_C(t)}{RC}-\frac{dv_C(t)}{dt}\right]=\mathcal{L}\left[0\right] $$

The supply is constant for $t\geq 0$, so its transform is $V_S$ times $\frac{1}{s}$:

$$ \frac{V_S}{sRC}-\frac{V_C(s)}{RC}-sV_C(s)+v_C(0^{-})=0 $$

Moving the terms with $V_C(s)$ to one side:

$$ \frac{V_S}{sRC}+v_C(0^{-})=\frac{V_C(s)}{RC}+sV_C(s) $$

Factoring out $V_C(s)$ and dividing:

$$ \frac{V_S}{sRC}+v_C(0^{-})=V_C(s)\left[\frac{1}{RC}+s\right] $$

$$ V_C(s)=\frac{\frac{V_S}{sRC}+v_C(0^{-})}{s+\frac{1}{RC}} $$

Splitting this into two fractions separates the effect of the supply from the effect of the initial condition:

$$ V_C(s)=\frac{\frac{V_S}{sRC}}{s+\frac{1}{RC}}+\frac{v_C(0^{-})}{s+\frac{1}{RC}} $$

$$ V_C(s)=\frac{\frac{V_S}{RC}}{s\left(s+\frac{1}{RC}\right)}+\frac{v_C(0^{-})}{s+\frac{1}{RC}} $$

The second fraction already matches one of our transform pairs. The first one doesn't, so we use partial fraction expansion:

$$ V_C(s)=\frac{A}{s}+\frac{B}{s+\frac{1}{RC}}+\frac{v_C(0^{-})}{s+\frac{1}{RC}} $$

$$ A=\left.\frac{\frac{V_S}{RC}}{s+\frac{1}{RC}}\right|_{s=0}=\frac{\frac{V_S}{RC}}{\frac{1}{RC}}=V_S $$

$$ B=\left.\frac{\frac{V_S}{RC}}{s}\right|_{s=-\frac{1}{RC}}=\frac{\frac{V_S}{RC}}{-\frac{1}{RC}}=-V_S $$

Substituting $A$ and $B$:

$$ V_C(s)=\frac{V_S}{s}-\frac{V_S}{s+\frac{1}{RC}}+\frac{v_C(0^{-})}{s+\frac{1}{RC}} $$

Every term now matches a transform pair, so we can transform back to the time domain:

$$ \mathcal{L}^{-1}\left[V_C(s)\right]=\mathcal{L}^{-1}\left[\frac{V_S}{s}-\frac{V_S}{s+\frac{1}{RC}}+\frac{v_C(0^{-})}{s+\frac{1}{RC}}\right] $$

$$ v_C(t)=V_S-V_S\exp\left(\frac{-t}{RC}\right)+v_C(0^{-})\exp\left(\frac{-t}{RC}\right) $$

Grouping the two exponential terms gives the same answer as before:

$$ v_C(t)=V_S+\left[v_C(0^{-})-V_S\right]\exp\left(\frac{-t}{RC}\right) $$

### Discharging Inductor using Laplace Transforms

```{index} RL Circuit

```

This is the same circuit as in {numref}`inductor-discharging`, repeated here for convenience.

```{figure} inductor-discharging.svg
---
height: 300px
name: inductor-discharging-laplace
---
```

We start with KVL around the loop and use the Laplace Transform to solve for $i_L(t)$.

$$ -v_L(t)-v_R(t)=0 $$

$$ v_L(t)+v_R(t)=0 $$

The differential equation comes from the same steps as before:

$$ v_L(t)=L\frac{di_L(t)}{dt} $$

$$ v_R(t)=Ri_L(t) $$

$$ L\frac{di_L(t)}{dt}+Ri_L(t)=0 $$

Dividing by $L$:

$$ \frac{di_L(t)}{dt}+\frac{R}{L}i_L(t)=0 $$

Taking the Laplace transform of both sides. We write $I(s)$ for the transform of $i_L(t)$:

$$ \mathcal{L}\left[\frac{di_L(t)}{dt}+\frac{R}{L}i_L(t)\right]=\mathcal{L}\left[0\right] $$

$$ sI(s)-i_L(0^{-})+\frac{R}{L}I(s)=0 $$

Solving for $I(s)$:

$$ sI(s)+\frac{R}{L}I(s)=i_L(0^{-}) $$

$$ I(s)\left[s+\frac{R}{L}\right]=i_L(0^{-}) $$

$$ I(s)=\frac{i_L(0^{-})}{s+\frac{R}{L}} $$

Transforming back to the time domain, this time with $\alpha=\frac{R}{L}$:

$$ \mathcal{L}^{-1}\left[I(s)\right]=\mathcal{L}^{-1}\left[\frac{i_L(0^{-})}{s+\frac{R}{L}}\right] $$

$$ i_L(t)=i_L(0^{-})\exp\left(\frac{-Rt}{L}\right) $$

Writing the exponent in terms of $\frac{L}{R}$ shows that this is the same answer as before:

$$ i_L(t)=i_L(0^{-})\exp\left(\frac{-t}{\frac{L}{R}}\right) $$

### Charging Inductor using Laplace Transforms

```{index} RL Circuit

```

This is the same circuit as in {numref}`inductor-charging`, repeated here for convenience.

```{figure} inductor-charging.svg
---
height: 300px
name: inductor-charging-laplace
---
```

We start with KVL around the loop and use the Laplace Transform to solve for $i_L(t)$.

$$ V_S-v_R(t)-v_L(t)=0 $$

The differential equation comes from the same steps as before:

$$ v_L(t)=L\frac{di_L(t)}{dt} $$

$$ v_R(t)=Ri_L(t) $$

$$ V_S-Ri_L(t)-L\frac{di_L(t)}{dt}=0 $$

Dividing by $L$:

$$ \frac{V_S}{L}-\frac{R}{L}i_L(t)-\frac{di_L(t)}{dt}=0 $$

Taking the Laplace transform of both sides:

$$ \mathcal{L}\left[\frac{V_S}{L}-\frac{R}{L}i_L(t)-\frac{di_L(t)}{dt}\right]=\mathcal{L}\left[0\right] $$

$$ \frac{V_S}{sL}-\frac{R}{L}I(s)-sI(s)+i_L(0^{-})=0 $$

Moving the terms with $I(s)$ to one side and factoring:

$$ \frac{V_S}{sL}+i_L(0^{-})=sI(s)+\frac{R}{L}I(s) $$

$$ \frac{V_S}{sL}+i_L(0^{-})=I(s)\left[s+\frac{R}{L}\right] $$

Dividing, and then splitting the result into two fractions:

$$ \frac{\frac{V_S}{sL}+i_L(0^{-})}{s+\frac{R}{L}}=I(s) $$

$$ \frac{\frac{V_S}{sL}}{s+\frac{R}{L}}+\frac{i_L(0^{-})}{s+\frac{R}{L}}=I(s) $$

$$ \frac{\frac{V_S}{L}}{s(s+\frac{R}{L})}+\frac{i_L(0^{-})}{s+\frac{R}{L}}=I(s) $$

The first fraction needs a partial fraction expansion:

$$ \frac{A}{s}+\frac{B}{s+\frac{R}{L}}+\frac{i_L(0^{-})}{s+\frac{R}{L}}=I(s) $$

$$ A=\left.\frac{\frac{V_S}{L}}{s+\frac{R}{L}}\right|_{s=0}=\frac{\frac{V_S}{L}}{\frac{R}{L}}=\frac{V_S}{R} $$

$$ B=\left.\frac{\frac{V_S}{L}}{s}\right|_{s=-\frac{R}{L}}=\frac{\frac{V_S}{L}}{-\frac{R}{L}}=-\frac{V_S}{R} $$

Substituting $A$ and $B$:

$$ \frac{\frac{V_S}{R}}{s}-\frac{\frac{V_S}{R}}{s+\frac{R}{L}}+\frac{i_L(0^{-})}{s+\frac{R}{L}}=I(s) $$

Transforming back to the time domain:

$$ \frac{V_S}{R}-\frac{V_S}{R}\exp\left(\frac{-t}{\frac{L}{R}}\right)+i_L(0^{-})\exp\left(\frac{-t}{\frac{L}{R}}\right)=i_L(t) $$

Grouping the two exponential terms gives the same answer as before:

$$ i_L(t)=\frac{V_S}{R}+\left[i_L(0^{-})-\frac{V_S}{R}\right]\exp\left(\frac{-t}{\frac{L}{R}}\right) $$
