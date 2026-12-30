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

$$ i_C(t)+i_R(t)=0 $$

We know that the capacitor current is $C \frac{dv_C}{dt}$:

$$ i_C(t)=C\frac{dv_C(t)}{dt} $$

so that

$$ i_R(t)=\frac{v_C(t)}{R} $$

Moving all terms to the left-hand side:

$$ C\frac{dv_C(t)}{dt}+\frac{v_C(t)}{R}=0 $$

Getting $v_C(t)$ by itself:

$$ RC\frac{dv_C(t)}{dt}+v_C(t)=0 $$

$$ RC\frac{dv_C(t)}{dt}=-v_C(t) $$

$$ RCdv_C(t)=-v_C(t)dt $$

Rearranging:

$$ \frac{1}{v_C(t)}dv_C(t)=\frac{-1}{RC}dt $$

Integrating:

$$ \int_{v_C(0)}^{v_C(t)}\frac{1}{v_C(\mathcal{T})}dv_C(\mathcal{T})=\int_{0}^{t}\frac{-1}{RC}d\mathcal{T} $$

$$ \left.\ln~v_C(\mathcal{T})\right|_{v_C(0)}^{v_C(t)}=\left.\frac{-1}{RC}\mathcal{T}\right|_{0}^{t} $$

$$ \ln~v_C(t)-\ln~v_C(0)=\frac{-t}{RC}-\frac{-0}{RC} $$

$$ \ln~\frac{v_C(t)}{v_C(0)}=\frac{-t}{RC} $$

$$ \mathrm{e}^{\ln~\frac{v_C(t)}{v_C(0)}}=\mathrm{e}^{\frac{-t}{RC}} $$

$$ \frac{v_C(t)}{v_C(0)}=\mathrm{e}^{\frac{-t}{RC}} $$

$$ v_C(t)=v_C(0^{-})\mathrm{e}^{\frac{-t}{RC}} $$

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

$$ i_C(t)=C\frac{dv_C(t)}{dt} $$

$$ i_R(t)=\frac{V_S-v_C(t)}{R} $$

$$ \frac{V_S-v_C(t)}{R}-C\frac{dv_C(t)}{dt}=0 $$

$$ V_S-v_C(t)-RC\frac{dv_C(t)}{dt}=0 $$

$$ -RC\frac{dv_C(t)}{dt}=v_C(t)-V_S $$

$$ \frac{dv_C(t)}{dt}=\frac{v_C(t)-V_S}{-RC} $$

$$ dv_C(t)=\frac{(v_C(t)-V_S)dt}{-RC} $$

$$ \int_{v_C(0)}^{v_C(t)}\frac{1}{(v_C(\mathcal{T})-V_S)}dv_C(\mathcal{T})=\int_{0}^{t}\frac{-1}{RC}d\mathcal{T} $$

$$ \left.\ln~\left[v_C(\mathcal{T})-V_S\right]\right|_{v_C(0)}^{v_C(t)}=\left.\frac{-1}{RC}\mathcal{T}\right|_{0}^{t} $$

$$ \ln~\left[v_C(t)-V_S\right]-\ln~\left[v_C(0)-V_S\right]=\frac{-t}{RC}-\frac{-0}{RC} $$

$$ \ln~\frac{v_C(t)-V_S}{v_C(0)-V_S}=\frac{-t}{RC} $$

$$ \exp\left(\ln~\frac{v_C(t)-V_S}{v_C(0)-V_S}\right)=\exp\left(\frac{-t}{RC}\right) $$

$$ \frac{v_C(t)-V_S}{v_C(0)-V_S}=\exp\left(\frac{-t}{RC}\right) $$

$$ v_C(t)-V_S=(v_C(0)-V_S)\exp\left(\frac{-t}{RC}\right) $$

$$ v_C(t)=V_S+(v_C(0)-V_S)\exp\left(\frac{-t}{RC}\right) $$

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

$$ v_L(t)+v_R(t)=0 $$

$$ v_L(t)=L\frac{di_L(t)}{dt} $$

$$ v_R(t)=Ri_L(t) $$

$$ L\frac{di_L(t)}{dt}+Ri_L(t)=0 $$

$$ \frac{L}{R}\frac{di_L(t)}{dt}+i_L(t)=0 $$

$$ \frac{L}{R}\frac{di_L(t)}{dt}=-i_L(t) $$

$$ \frac{L}{R}di_L(t)=-i_L(t)dt $$

$$ \frac{1}{i_L(t)}di_L(t)=\frac{-1}{\frac{L}{R}}dt $$

$$ \int_{i_L(0)}^{i_L(t)}\frac{1}{i_L(\mathcal{T})}di_L(\mathcal{T})=\int_{0}^{t}\frac{-1}{\frac{L}{R}}d\mathcal{T} $$

$$ \left.\ln~i_L(\mathcal{T})\right|_{i_L(0)}^{i_L(t)}=\left.\frac{-1}{\frac{L}{R}}\mathcal{T}\right|_{0}^{t} $$

$$ \ln~i_L(t)-\ln~i_L(0)=\frac{-t}{\frac{L}{R}}-\frac{-0}{\frac{L}{R}} $$

$$ \ln~\frac{i_L(t)}{i_L(0)}=\frac{-t}{\frac{L}{R}} $$

$$ \exp\left({\ln~\frac{i_L(t)}{i_L(0)}}\right)=\exp\left({\frac{-t}{\frac{L}{R}}}\right) $$

$$ {\frac{i_L(t)}{i_L(0)}}=\exp\left({\frac{-t}{\frac{L}{R}}}\right) $$

$$ i_L(t)=i_L(0)\exp\left({\frac{-t}{\frac{L}{R}}}\right) $$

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

$$ v_L(t)=L\frac{di_L(t)}{dt} $$

$$ v_R(t)=Ri_L(t) $$

$$ V_S-Ri_L(t)-L\frac{di_L(t)}{dt}=0 $$

$$ \frac{V_S}{R}-i_L(t)-\frac{L}{R}\frac{di_L(t)}{dt}=0 $$

$$ -\frac{L}{R}\frac{di_L(t)}{dt}=i_L(t)-\frac{V_S}{R} $$

$$ \int_{i_L(0)}^{i_L(t)}\frac{1}{i_L(\mathcal{T})-\frac{V_S}{R}}di_L(\mathcal{T})=\int_{0}^{t}\frac{-1}{\frac{L}{R}}d\mathcal{T} $$

$$ \left.\ln~\left[i_L(\mathcal{T})-\frac{V_S}{R}\right]\right|_{i_L(0)}^{i_L(t)}=\left.\frac{-1}{\frac{L}{R}}\mathcal{T}\right|_{0}^{t} $$

$$ \ln~\left[i_L(t)-\frac{V_S}{R}\right]-\ln~\left[i_L(0)-\frac{V_S}{R}\right]=\frac{-t}{\frac{L}{R}}-\frac{-0}{\frac{L}{R}} $$

$$ \ln~\left[\frac{i_L(t)-\frac{V_S}{R}}{i_L(0)-\frac{V_S}{R}}\right]=\frac{-t}{\frac{L}{R}} $$

$$ \exp\left(\ln~\left[\frac{i_L(t)-\frac{V_S}{R}}{i_L(0)-\frac{V_S}{R}}\right]\right)=\exp\left(\frac{-t}{\frac{L}{R}}\right) $$

$$ \frac{i_L(t)-\frac{V_S}{R}}{i_L(0)-\frac{V_S}{R}}=\exp\left(\frac{-t}{\frac{L}{R}}\right) $$

$$ i_L(t)-\frac{V_S}{R}=\left(i_L(0)-\frac{V_S}{R}\right)\exp\left(\frac{-t}{\frac{L}{R}}\right) $$

$$ i_L(t)=\frac{V_S}{R}+\left(i_L(0)-\frac{V_S}{R}\right)\exp\left(\frac{-t}{\frac{L}{R}}\right) $$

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

$$ i_C(t)=C\frac{dv_C(t)}{dt} $$

$$ i_R(t)=\frac{v_C(t)}{R} $$

$$ C\frac{dv_C(t)}{dt}+\frac{v_C(t)}{R}=0 $$

$$ \frac{dv_C(t)}{dt}+\frac{1}{RC}v_C(t)=0 $$

$$ \mathcal{L}\left[\frac{dv_C(t)}{dt}+\frac{1}{RC}v_C(t)\right]=\mathcal{L}\left[0\right] $$

$$ sV_C(s)-v_C(0^{-})+\frac{V_C(s)}{RC}=0 $$

$$ sV_C(s)+\frac{V_C(s)}{RC}=v_C(0^{-}) $$

$$ V_C(s)\left[s+\frac{1}{RC}\right]=v_C(0^{-}) $$

$$ V_C(s)=\frac{v_C(0^{-})}{s+\frac{1}{RC}} $$

$$ \mathcal{L}^{-1}\left[V_C(s)\right]=\mathcal{L}^{-1}\left[\frac{v_C(0^{-})}{s+\frac{1}{RC}}\right] $$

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

$$ i_C(t)=C\frac{dv_C(t)}{dt} $$

$$ i_R(t)=\frac{V_S-v_C(t)}{R} $$

$$ \frac{V_S-v_C(t)}{R}-C\frac{dv_C(t)}{dt}=0 $$

$$ \frac{V_S}{RC}-\frac{v_C(t)}{RC}-\frac{dv_C(t)}{dt}=0 $$

$$ \mathcal{L}\left[\frac{V_S}{RC}-\frac{v_C(t)}{RC}-\frac{dv_C(t)}{dt}\right]=\mathcal{L}\left[0\right] $$

$$ \frac{V_S}{sRC}-\frac{V_C(s)}{RC}-sV_C(s)+v_C(0^{-})=0 $$

$$ \frac{V_S}{sRC}+v_C(0^{-})=\frac{V_C(s)}{RC}+sV_C(s) $$

$$ \frac{V_S}{sRC}+v_C(0^{-})=V_C(s)\left[\frac{1}{RC}+s\right] $$

$$ V_C(s)=\frac{\frac{V_S}{sRC}+v_C(0^{-})}{s+\frac{1}{RC}} $$

$$ V_C(s)=\frac{\frac{V_S}{sRC}}{s+\frac{1}{RC}}+\frac{v_C(0^{-})}{s+\frac{1}{RC}} $$

$$ V_C(s)=\frac{\frac{V_S}{RC}}{s\left(s+\frac{1}{RC}\right)}+\frac{v_C(0^{-})}{s+\frac{1}{RC}} $$

$$ V_C(s)=\frac{A}{s}+\frac{B}{s+\frac{1}{RC}}+\frac{v_C(0^{-})}{s+\frac{1}{RC}} $$

$$ A=\left.\frac{\frac{V_S}{RC}}{s+\frac{1}{RC}}\right|_{s=0}=\frac{\frac{V_S}{RC}}{\frac{1}{RC}}=V_S $$

$$ B=\left.\frac{\frac{V_S}{RC}}{s}\right|_{s=-\frac{1}{RC}}=\frac{\frac{V_S}{RC}}{-\frac{1}{RC}}=-V_S $$

$$ V_C(s)=\frac{V_S}{s}-\frac{V_S}{s+\frac{1}{RC}}+\frac{v_C(0^{-})}{s+\frac{1}{RC}} $$

$$ \mathcal{L}^{-1}\left[V_C(s)\right]=\mathcal{L}^{-1}\left[\frac{V_S}{s}-\frac{V_S}{s+\frac{1}{RC}}+\frac{v_C(0^{-})}{s+\frac{1}{RC}}\right] $$

$$ v_C(t)=V_S-V_S\exp\left(\frac{-t}{RC}\right)+v_C(0^{-})\exp\left(\frac{-t}{RC}\right) $$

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

$$ v_L(t)=L\frac{di_L(t)}{dt} $$

$$ v_R(t)=Ri_L(t) $$

$$ L\frac{di_L(t)}{dt}+Ri_L(t)=0 $$

$$ \frac{di_L(t)}{dt}+\frac{R}{L}i_L(t)=0 $$

$$ \mathcal{L}\left[\frac{di_L(t)}{dt}+\frac{R}{L}i_L(t)\right]=\mathcal{L}\left[0\right] $$

$$ sI(s)-i_L(0^{-})+\frac{R}{L}I(s)=0 $$

$$ sI(s)+\frac{R}{L}I(s)=i_L(0^{-}) $$

$$ I(s)\left[s+\frac{R}{L}\right]=i_L(0^{-}) $$

$$ I(s)=\frac{i_L(0^{-})}{s+\frac{R}{L}} $$

$$ \mathcal{L}^{-1}\left[I(s)\right]=\mathcal{L}^{-1}\left[\frac{i_L(0^{-})}{s+\frac{R}{L}}\right] $$

$$ i_L(t)=i_L(0^{-})\exp\left(\frac{-Rt}{L}\right) $$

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

$$ v_L(t)=L\frac{di_L(t)}{dt} $$

$$ v_R(t)=Ri_L(t) $$

$$ V_S-Ri_L(t)-L\frac{di_L(t)}{dt}=0 $$

$$ \frac{V_S}{L}-\frac{R}{L}i_L(t)-\frac{di_L(t)}{dt}=0 $$

$$ \mathcal{L}\left[\frac{V_S}{L}-\frac{R}{L}i_L(t)-\frac{di_L(t)}{dt}\right]=\mathcal{L}\left[0\right] $$

$$ \frac{V_S}{sL}-\frac{R}{L}I(s)-sI(s)+i_L(0^{-})=0 $$

$$ \frac{V_S}{sL}+i_L(0^{-})=sI(s)+\frac{R}{L}I(s) $$

$$ \frac{V_S}{sL}+i_L(0^{-})=I(s)\left[s+\frac{R}{L}\right] $$

$$ \frac{\frac{V_S}{sL}+i_L(0^{-})}{s+\frac{R}{L}}=I(s) $$

$$ \frac{\frac{V_S}{sL}}{s+\frac{R}{L}}+\frac{i_L(0^{-})}{s+\frac{R}{L}}=I(s) $$

$$ \frac{\frac{V_S}{L}}{s(s+\frac{R}{L})}+\frac{i_L(0^{-})}{s+\frac{R}{L}}=I(s) $$

$$ \frac{A}{s}+\frac{B}{s+\frac{R}{L}}+\frac{i_L(0^{-})}{s+\frac{R}{L}}=I(s) $$

$$ A=\left.\frac{\frac{V_S}{L}}{s+\frac{R}{L}}\right|_{s=0}=\frac{\frac{V_S}{L}}{\frac{R}{L}}=\frac{V_S}{R} $$

$$ B=\left.\frac{\frac{V_S}{L}}{s}\right|_{s=-\frac{R}{L}}=\frac{\frac{V_S}{L}}{-\frac{R}{L}}=-\frac{V_S}{R} $$

$$ \frac{\frac{V_S}{R}}{s}-\frac{\frac{V_S}{R}}{s+\frac{R}{L}}+\frac{i_L(0^{-})}{s+\frac{R}{L}}=I(s) $$

$$ \frac{V_S}{R}-\frac{V_S}{R}\exp\left(\frac{-t}{\frac{L}{R}}\right)+i_L(0^{-})\exp\left(\frac{-t}{\frac{L}{R}}\right)=i_L(t) $$

$$ i_L(t)=\frac{V_S}{R}+\left[i_L(0^{-})-\frac{V_S}{R}\right]\exp\left(\frac{-t}{\frac{L}{R}}\right) $$
