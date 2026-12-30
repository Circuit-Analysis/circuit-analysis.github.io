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

(content:chapter:stepbystep)=

# More Complex Circuits using the "Step-by-step Method"

```{code-cell} ipython3
:tags: [remove-input, remove-output]
:load: includes/python_imports.py
```

In the {ref}`content:chapter:transients` chapter we solved a differential equation for each circuit. Look back at the answers and you will see that they all have the same form. Every voltage and current is a constant plus a decaying exponential

$$ x(t)=K_1+K_2\exp\left(\frac{-t}{\tau}\right) $$

where $x(t)$ is any voltage or current in the circuit. If we already know the form of the answer, we don't need to solve the differential equation. We only need three numbers: $K_1$, $K_2$ and $\tau$.

Two of them come from looking at the start and the end of the transient. After a long time the exponential is zero, so $K_1$ is the final value

$$ K_1=x(\infty) $$

Just after $t=0$ the exponential is equal to 1, so $x(0^{+})=K_1+K_2$ and

$$ K_2=x(0^{+})-x(\infty) $$

The third number, the time constant $\tau$, depends on the storage element and the resistance connected to it. The circuit around the storage element may have several resistors, so we use the Thevenin resistance seen by the storage element

$$ \tau=R_{TH}C\quad\text{or}\quad\tau=\frac{L}{R_{TH}} $$

This method works when the supplies are DC and the circuit has a single capacitor or a single inductor. It also works if there are several that can be combined into one equivalent capacitor or inductor. These are called first-order circuits. 

```{admonition} Note
:class: danger
A circuit with both a capacitor and an inductor needs a different approach.
```

## Finding the Initial and Final Conditions

```{index} Initial Condition

```

```{index} Final Condition

```

Two facts about capacitors and inductors are all we need.

**When nothing is changing**, the current through a capacitor is zero and the voltage across an inductor is zero. If a switch has been in one position for a long time we can replace

- a capacitor with an open, and
- an inductor with a short.

What is left is a DC circuit with only supplies and resistors.

**At the moment a switch moves**, the voltage across a capacitor and the current through an inductor cannot jump. They have the same value just before the switch moves, $t=0^{-}$, and just after, $t=0^{+}$

$$ v_C(0^{+})=v_C(0^{-})\quad\text{and}\quad i_L(0^{+})=i_L(0^{-}) $$

Be careful: this is only true for those two quantities. Every other voltage and current in the circuit *can* jump. That is why finding the initial condition usually takes two parts. First, find $v_C$ or $i_L$ just before the switch moves. Then use that value in the circuit *after* the switch has moved to find the voltage or current you were asked for.

## The Steps

```{admonition} Steps for First-order Transient Analysis
- Find the initial condition.
- Find the final condition.
- Use the initial and final conditions to solve for $K_1$ and $K_2$.
- Find Thevenin resistance around the storage element (capacitor or inductor).
- Use Thevenin resistance to find $\tau$.
- Write time-domain voltage or current as $x(t)=K_1+K_2\exp(\frac{-t}{\tau})$.
```

In all of the examples below, assume that the switch has been in its original position for a long time before $t=0$.

## Examples

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='step-capacitor-discharge.svg') as d:
    d += (Vs := elm.Battery().up().reverse().label('$V_S$\n12 V', loc='bottom'))
    d += (R1 := elm.Resistor().right().label('$R_1$\n$2~\\mathrm{k\\Omega}$'))
    d += (S := elm.SwitchSpdt2(action='close').up().anchor('b').at(R1.end))
    d += elm.Label().at(S.c).label('$t=0$', loc='right', ofst=(0.2, -0.6))
    d += elm.Capacitor().at(S.a).down().toy(Vs.start).label('$C$\n$100~\\mathrm{\\mu F}$', loc='bottom')
    d += elm.Line().at(S.c).right()
    d += elm.Resistor().down().toy(Vs.start).label('$R_2$\n$5~\\mathrm{k\\Omega}$', loc='bottom').label(['+', '$v_{OUT}(t)$', '-'], loc='top')
    d += elm.Line().left().tox(Vs.start)
```

`````{admonition} Example

Write an expression for $v\tss{OUT}(t)$ for $t\geq 0$.

```{figure} step-capacitor-discharge.svg
---
height: 300px
name: step-capacitor-discharge
---
```

````{admonition} Solution
:class: tip, dropdown

**Initial condition**

Before the switch moves, the capacitor is connected to the supply through $R_1$. After a long time no current flows, so there is no voltage across $R_1$ and the capacitor has charged to the full supply voltage

$$ v_C(0^{-})=12~\text{V} $$

The capacitor voltage cannot jump. Once the switch moves, the capacitor is connected directly across $R_2$, so

$$ v_{OUT}(0^{+})=v_C(0^{+})=12~\text{V} $$

**Final condition**

There is no supply in the circuit after the switch moves. The capacitor discharges completely

$$ v_{OUT}(\infty)=0~\text{V} $$

**Solve for $K_1$ and $K_2$**

$$ K_1=v_{OUT}(\infty)=0~\text{V} $$

$$ K_2=v_{OUT}(0^{+})-v_{OUT}(\infty)=12~\text{V} $$

**Thevenin resistance and time constant**

The capacitor is only connected to $R_2$, so $R_{TH}=5~\text{k}\Omega$ and

$$ \tau=R_{TH}C=(5~\text{k}\Omega)(100~\mu\text{F})=0.5~\text{s} $$

**Answer**

$$ v_{OUT}(t)=12\exp\left(\frac{-t}{0.5}\right)~\text{V} $$
````

`````

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='step-inductor-discharge.svg') as d:
    d += (Vs := elm.Battery().up().length(5).reverse().label('$V_S$\n10 V', loc='bottom'))
    d += (R1 := elm.Resistor().right().label('$R_1$\n$6~\\mathrm{k\\Omega}$'))
    d += (S := elm.SwitchSpdt2(action='close').up().anchor('b').at(R1.end))
    d += elm.Label().at(S.c).label('$t=0$', loc='right', ofst=(0.2, -0.6))
    d += elm.Resistor().at(S.a).down().length(2.1).label('$R_2$\n$4~\\mathrm{k\\Omega}$', loc='bottom')
    d += elm.Inductor().down().toy(Vs.start).label('$L$\n$10~\\mathrm{mH}$', loc='bottom')
    d += elm.Line().at(S.c).right()
    d += elm.Resistor().down().toy(Vs.start).label('$R_3$\n$1~\\mathrm{k\\Omega}$', loc='bottom').label(['+', '$v_{OUT}(t)$', '-'], loc='top')
    d += elm.Line().left().tox(Vs.start)
```

`````{admonition} Example

Write an expression for $v\tss{OUT}(t)$ for $t\geq 0$.

```{figure} step-inductor-discharge.svg
---
height: 360px
name: step-inductor-discharge
---
```

````{admonition} Solution
:class: tip, dropdown

**Initial condition**

Before the switch moves, the inductor acts like a short. The current from the supply flows through $R_1$, $R_2$ and down through the inductor

$$ i_L(0^{-})=\frac{10~\text{V}}{6~\text{k}\Omega+4~\text{k}\Omega}=1~\text{mA} $$

The inductor current cannot jump, so $1~\text{mA}$ is still flowing *down* through the inductor just after the switch moves. Follow it around the new loop: it comes back *up* through $R_3$. That is opposite to the polarity marked for $v_{OUT}(t)$, so

$$ v_{OUT}(0^{+})=-(1~\text{mA})(1~\text{k}\Omega)=-1~\text{V} $$

**Final condition**

There is no supply in the circuit after the switch moves, so the current dies away

$$ v_{OUT}(\infty)=0~\text{V} $$

**Solve for $K_1$ and $K_2$**

$$ K_1=0~\text{V} $$

$$ K_2=-1~\text{V}-0~\text{V}=-1~\text{V} $$

**Thevenin resistance and time constant**

The inductor sees $R_2$ and $R_3$ in series

$$ R_{TH}=4~\text{k}\Omega+1~\text{k}\Omega=5~\text{k}\Omega $$

$$ \tau=\frac{L}{R_{TH}}=\frac{10~\text{mH}}{5~\text{k}\Omega}=2~\mu\text{s} $$

**Answer**

$$ v_{OUT}(t)=-\exp\left(\frac{-t}{2~\mu\text{s}}\right)~\text{V} $$
````

`````

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='step-capacitor-charge.svg') as d:
    d += (Vs := elm.Battery().up().reverse().label('$V_S$\n15 V', loc='bottom'))
    d += elm.Resistor().right().label('$R_1$\n$3~\\mathrm{k\\Omega}$')
    d += elm.Switch(action='close').right().length(2).label('$t=0$')
    d.push()
    d += elm.Resistor().down().label('$R_2$\n$6~\\mathrm{k\\Omega}$', loc='top')
    d.pop()
    d += elm.Line().right()
    d += elm.Capacitor().down().label('$C$\n$200~\\mathrm{nF}$', loc='top').label(['+', '$v_C(t)$', '-'], loc='bottom')
    d += elm.Line().left().tox(Vs.start)
```

`````{admonition} Example

Write an expression for $v_C(t)$ for $t\geq 0$.

```{figure} step-capacitor-charge.svg
---
height: 300px
name: step-capacitor-charge
---
```

````{admonition} Solution
:class: tip, dropdown

**Initial condition**

Before the switch closes, the capacitor is only connected to $R_2$. Any charge it had is long gone

$$ v_C(0^{+})=v_C(0^{-})=0~\text{V} $$

**Final condition**

After a long time the capacitor acts like an open. That leaves a voltage divider

$$ v_C(\infty)=(15~\text{V})\left[\frac{6~\text{k}\Omega}{3~\text{k}\Omega+6~\text{k}\Omega}\right]=10~\text{V} $$

**Solve for $K_1$ and $K_2$**

$$ K_1=10~\text{V} $$

$$ K_2=0~\text{V}-10~\text{V}=-10~\text{V} $$

**Thevenin resistance and time constant**

Replace the supply with a short. From the capacitor, $R_1$ and $R_2$ are in parallel

$$ R_{TH}=\frac{(3~\text{k}\Omega)(6~\text{k}\Omega)}{3~\text{k}\Omega+6~\text{k}\Omega}=2~\text{k}\Omega $$

$$ \tau=R_{TH}C=(2~\text{k}\Omega)(200~\text{nF})=0.4~\text{ms} $$

**Answer**

$$ v_C(t)=10-10\exp\left(\frac{-t}{0.4~\text{ms}}\right)~\text{V} $$
````

`````

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='step-inductor-charge.svg') as d:
    d += (Vs := elm.Battery().up().reverse().label('$V_S$\n12 V', loc='bottom'))
    d += elm.Switch(action='close').right().length(2).label('$t=0$')
    d += elm.Resistor().right().label('$R_1$\n$3~\\Omega$')
    d.push()
    d += elm.Resistor().down().label('$R_2$\n$4~\\Omega$', loc='top').label(['+', '$v_O(t)$', '-'], loc='bottom')
    d.pop()
    d += elm.Line().right()
    d += elm.Inductor().down().label('$L$\n$2~\\mathrm{H}$', loc='bottom')
    d += elm.Line().left().tox(Vs.start)
```

`````{admonition} Example

Write an expression for $v\tss{O}(t)$ for $t\geq 0$.

```{figure} step-inductor-charge.svg
---
height: 300px
name: step-inductor-charge
---
```

````{admonition} Solution
:class: tip, dropdown

**Initial condition**

Before the switch closes, there is no supply connected and no current in the inductor

$$ i_L(0^{+})=i_L(0^{-})=0~\text{A} $$

With no current, the inductor acts like an open just after the switch closes. $R_1$ and $R_2$ form a voltage divider

$$ v_O(0^{+})=(12~\text{V})\left[\frac{4~\Omega}{3~\Omega+4~\Omega}\right]=6.86~\text{V} $$

Notice that $v_O(t)$ was zero before the switch closed. It is not a capacitor voltage, so it can jump.

**Final condition**

After a long time the inductor acts like a short. $R_2$ is in parallel with that short, so

$$ v_O(\infty)=0~\text{V} $$

**Solve for $K_1$ and $K_2$**

$$ K_1=0~\text{V} $$

$$ K_2=6.86~\text{V}-0~\text{V}=6.86~\text{V} $$

**Thevenin resistance and time constant**

Replace the supply with a short. From the inductor, $R_1$ and $R_2$ are in parallel

$$ R_{TH}=\frac{(3~\Omega)(4~\Omega)}{3~\Omega+4~\Omega}=1.714~\Omega $$

$$ \tau=\frac{L}{R_{TH}}=\frac{2~\text{H}}{1.714~\Omega}=1.167~\text{s} $$

**Answer**

$$ v_O(t)=6.86\exp\left(\frac{-t}{1.167}\right)~\text{V} $$
````

`````

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='step-two-supplies.svg') as d:
    d += (Vs := elm.Battery().up().length(7).reverse().label('$V_{S1}$\n12 V', loc='bottom'))
    d += elm.Resistor().right().label('$R_1$\n$1~\\Omega$')
    d.push()
    d += elm.Capacitor().down().toy(Vs.start).label('$C$\n$2~\\mathrm{F}$', loc='top')
    d.pop()
    d += elm.Resistor().right().label('$R_2$\n$2~\\Omega$')
    d.push()
    d += elm.Switch(action='open').down().length(2).label('$t=0$', loc='bottom', ofst=0.4)
    d += elm.Resistor().down().length(2.5).label('$R_3$\n$2~\\Omega$', loc='top')
    d += elm.Battery().down().toy(Vs.start).label('$V_{S2}$\n8 V', loc='top')
    d.pop()
    d += elm.Line().right()
    d += elm.Resistor().down().toy(Vs.start).label('$R_4$\n$2~\\Omega$', loc='top').label(['+', '$v_O(t)$', '-'], loc='bottom')
    d += elm.Line().left().tox(Vs.start)
```

`````{admonition} Example

Write an expression for $v\tss{O}(t)$ for $t\geq 0$.

```{figure} step-two-supplies.svg
---
height: 400px
name: step-two-supplies
---
```

````{admonition} Solution
:class: tip, dropdown

**Initial condition**

Before the switch opens, both supplies are connected. Replace the capacitor with an open and find its voltage using nodal analysis. The bottom node is the reference. The voltage at the top of the capacitor is $v_C$ and the voltage at the top of $R_4$ is $v_O$. Using the currents leaving each node

$$ \frac{v_C-12}{1~\Omega}+\frac{v_C-v_O}{2~\Omega}=0 $$

$$ \frac{v_O-v_C}{2~\Omega}+\frac{v_O-8}{2~\Omega}+\frac{v_O}{2~\Omega}=0 $$

Solving these gives $v_C(0^{-})=10~\text{V}$ and $v_O(0^{-})=6~\text{V}$.

The capacitor voltage is still $10~\text{V}$ just after the switch opens, but $v_O$ is free to jump. With $R_3$ and the $8~\text{V}$ supply disconnected, $R_2$ and $R_4$ form a voltage divider across the capacitor

$$ v_O(0^{+})=(10~\text{V})\left[\frac{2~\Omega}{2~\Omega+2~\Omega}\right]=5~\text{V} $$

**Final condition**

Replace the capacitor with an open again. Now $R_1$, $R_2$ and $R_4$ are in series with the $12~\text{V}$ supply

$$ v_O(\infty)=(12~\text{V})\left[\frac{2~\Omega}{1~\Omega+2~\Omega+2~\Omega}\right]=4.8~\text{V} $$

**Solve for $K_1$ and $K_2$**

$$ K_1=4.8~\text{V} $$

$$ K_2=5~\text{V}-4.8~\text{V}=0.2~\text{V} $$

**Thevenin resistance and time constant**

Replace the $12~\text{V}$ supply with a short. From the capacitor, $R_1$ is in parallel with the series combination of $R_2$ and $R_4$

$$ R_{TH}=\frac{(1~\Omega)(2~\Omega+2~\Omega)}{1~\Omega+2~\Omega+2~\Omega}=0.8~\Omega $$

$$ \tau=R_{TH}C=(0.8~\Omega)(2~\text{F})=1.6~\text{s} $$

**Answer**

$$ v_O(t)=4.8+0.2\exp\left(\frac{-t}{1.6}\right)~\text{V} $$
````

`````

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='step-shorting-switch.svg') as d:
    d += (Vs := elm.Battery().up().reverse().label('$V_S$\n6 V', loc='bottom'))
    d += elm.Resistor().right().label('$R_1$\n$2~\\mathrm{k\\Omega}$')
    d.push()
    d += elm.Switch(action='close').down().label('$t=0$', loc='top')
    d.pop()
    d += elm.Resistor().right().label('$R_2$\n$4~\\mathrm{k\\Omega}$')
    d.push()
    d += elm.Capacitor().down().label('$C$\n$100~\\mathrm{\\mu F}$', loc='top')
    d.pop()
    d += elm.Resistor().right().label('$R_3$\n$4~\\mathrm{k\\Omega}$')
    d += elm.Resistor().down().label('$R_4$\n$2~\\mathrm{k\\Omega}$', loc='top').label(['+', '$v_O(t)$', '-'], loc='bottom')
    d += elm.Line().left().tox(Vs.start)
```

`````{admonition} Example

Write an expression for $v\tss{O}(t)$ for $t\geq 0$.

```{figure} step-shorting-switch.svg
---
height: 300px
name: step-shorting-switch
---
```

````{admonition} Solution
:class: tip, dropdown

**Initial condition**

Before the switch closes, replace the capacitor with an open. All four resistors are in series with the supply. The capacitor voltage is the voltage across $R_3$ and $R_4$ together

$$ v_C(0^{-})=(6~\text{V})\left[\frac{4~\text{k}\Omega+2~\text{k}\Omega}{2~\text{k}\Omega+4~\text{k}\Omega+4~\text{k}\Omega+2~\text{k}\Omega}\right]=3~\text{V} $$

This does not change when the switch closes. The output is found with a voltage divider across the capacitor

$$ v_O(0^{+})=(3~\text{V})\left[\frac{2~\text{k}\Omega}{4~\text{k}\Omega+2~\text{k}\Omega}\right]=1~\text{V} $$

**Final condition**

The closed switch connects the left side of $R_2$ to the bottom node. The supply can no longer deliver any current to the right side of the circuit, so the capacitor discharges

$$ v_O(\infty)=0~\text{V} $$

**Solve for $K_1$ and $K_2$**

$$ K_1=0~\text{V} $$

$$ K_2=1~\text{V}-0~\text{V}=1~\text{V} $$

**Thevenin resistance and time constant**

From the capacitor, $R_2$ is in parallel with the series combination of $R_3$ and $R_4$. $R_1$ is not included because the closed switch shorts it out of this part of the circuit

$$ R_{TH}=\frac{(4~\text{k}\Omega)(4~\text{k}\Omega+2~\text{k}\Omega)}{4~\text{k}\Omega+4~\text{k}\Omega+2~\text{k}\Omega}=2.4~\text{k}\Omega $$

$$ \tau=R_{TH}C=(2.4~\text{k}\Omega)(100~\mu\text{F})=0.24~\text{s} $$

**Answer**

$$ v_O(t)=\exp\left(\frac{-t}{0.24}\right)~\text{V} $$
````

`````

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='step-inductor-current.svg') as d:
    d += (Vs := elm.Battery().up().reverse().label('$V_S$\n24 V', loc='bottom'))
    d += elm.Resistor().right().label('$R_1$\n$4~\\Omega$')
    d += elm.Switch(action='open').right().length(2).label('$t=0$')
    d.push()
    d += (R2 := elm.Resistor().down().label('$R_2$\n$12~\\Omega$', loc='top'))
    d += elm.CurrentLabelInline(direction='in').at(R2).label('$i_O(t)$', loc='bottom')
    d.pop()
    d += elm.Resistor().right().label('$R_3$\n$6~\\Omega$')
    d += elm.Inductor().down().label('$L$\n$2~\\mathrm{H}$', loc='bottom')
    d += elm.Line().left().tox(Vs.start)
```

`````{admonition} Example

Write an expression for $i\tss{O}(t)$ for $t\geq 0$.

```{figure} step-inductor-current.svg
---
height: 300px
name: step-inductor-current
---
```

````{admonition} Solution
:class: tip, dropdown

**Initial condition**

Before the switch opens, replace the inductor with a short. $R_2$ and $R_3$ are in parallel, and that combination is in series with $R_1$. The current from the supply is

$$ I=\frac{24~\text{V}}{4~\Omega+\frac{(12~\Omega)(6~\Omega)}{12~\Omega+6~\Omega}}=\frac{24~\text{V}}{8~\Omega}=3~\text{A} $$

Use a current divider to find the part that flows through $R_3$ and the inductor

$$ i_L(0^{-})=(3~\text{A})\left[\frac{12~\Omega}{12~\Omega+6~\Omega}\right]=2~\text{A} $$

The inductor current cannot jump, so $2~\text{A}$ is still flowing down through the inductor just after the switch opens. The only path left for it is up through $R_2$. That is opposite to the direction marked for $i_O(t)$

$$ i_O(0^{+})=-2~\text{A} $$

Notice that $i_O(t)$ was $+1~\text{A}$ just before the switch opened. It changed direction in an instant.

**Final condition**

There is no supply in the circuit after the switch opens, so the current dies away

$$ i_O(\infty)=0~\text{A} $$

**Solve for $K_1$ and $K_2$**

$$ K_1=0~\text{A} $$

$$ K_2=-2~\text{A}-0~\text{A}=-2~\text{A} $$

**Thevenin resistance and time constant**

The inductor sees $R_2$ and $R_3$ in series

$$ R_{TH}=12~\Omega+6~\Omega=18~\Omega $$

$$ \tau=\frac{L}{R_{TH}}=\frac{2~\text{H}}{18~\Omega}=0.111~\text{s} $$

**Answer**

$$ i_O(t)=-2\exp\left(\frac{-t}{0.111}\right)~\text{A} $$
````

`````

The last two examples have no component values. The steps are the same, but the answers are formulas that work for any circuit with the same layout.

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='step-capacitor-symbolic.svg') as d:
    d += (Vs := elm.Battery().up().reverse().label('$V_S$', loc='bottom'))
    d += (LineT := elm.Line().right().length(2))
    d += (S := elm.SwitchSpdt2(action='close').left().flip().anchor('b').at(LineT.end))
    d += elm.Label().at((S.b.x, S.b.y + 0.4)).label('$t=0$')
    d += elm.Line().at(S.c).toy(Vs.start).down()
    d += elm.Resistor().at(S.a).right().label('$R_1$')
    d.push()
    d += elm.Capacitor().down().toy(Vs.start).label('$C$', loc='top')
    d.pop()
    d += (LineO := elm.Line().right())
    d += elm.CurrentLabelInline(direction='in', ofst=0).at(LineO).label('$i_O(t)$')
    d += elm.Resistor().at(LineO.end).down().toy(Vs.start).label('$R_2$', loc='bottom')
    d += elm.Line().left().tox(Vs.start)
```

`````{admonition} Example

Write an expression for $i\tss{O}(t)$ for $t\geq 0$.

```{figure} step-capacitor-symbolic.svg
---
height: 300px
name: step-capacitor-symbolic
---
```

````{admonition} Solution
:class: tip, dropdown

**Initial condition**

Before the switch moves, replace the capacitor with an open. The capacitor voltage is set by a voltage divider

$$ v_C(0^{-})=V_S\left[\frac{R_2}{R_1+R_2}\right] $$

The capacitor voltage cannot jump, and $R_2$ is connected directly across the capacitor. Use Ohm's law

$$ i_O(0^{+})=\frac{v_C(0^{+})}{R_2}=\frac{V_S}{R_1+R_2} $$

**Final condition**

There is no supply in the circuit after the switch moves

$$ i_O(\infty)=0 $$

**Solve for $K_1$ and $K_2$**

$$ K_1=0 $$

$$ K_2=\frac{V_S}{R_1+R_2} $$

**Thevenin resistance and time constant**

The switch now connects the left side of $R_1$ to the bottom node. From the capacitor, $R_1$ and $R_2$ are in parallel

$$ R_{TH}=\frac{R_1R_2}{R_1+R_2} $$

$$ \tau=R_{TH}C=\frac{R_1R_2C}{R_1+R_2} $$

**Answer**

$$ i_O(t)=\frac{V_S}{R_1+R_2}\exp\left(\frac{-t(R_1+R_2)}{R_1R_2C}\right) $$
````

`````

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='step-inductor-symbolic.svg') as d:
    d += (Is := elm.SourceI().up().label('$I_S$'))
    d += (LineT := elm.Line().right().length(2.5))
    d += (S := elm.SwitchSpdt2(action='close').left().flip().anchor('b').at(LineT.end))
    d += elm.Label().at((S.b.x, S.b.y + 0.4)).label('$t=0$')
    d += elm.Resistor().at(S.c).down().toy(Is.start).label('$R_2$', loc='top').label(['+', '$v_O(t)$', '-'], loc='bottom')
    d += elm.Resistor().at(S.a).right().label('$R_1$')
    d += elm.Inductor().down().toy(Is.start).label('$L$', loc='bottom')
    d += elm.Line().left().tox(Is.start)
```

`````{admonition} Example

Write an expression for $v\tss{O}(t)$ for $t\geq 0$.

```{figure} step-inductor-symbolic.svg
---
height: 300px
name: step-inductor-symbolic
---
```

````{admonition} Solution
:class: tip, dropdown

**Initial condition**

Before the switch moves, all of the current from the supply flows through $R_1$ and down through the inductor

$$ i_L(0^{-})=I_S $$

The inductor current cannot jump. Just after the switch moves, $I_S$ is still flowing down through the inductor and returns up through $R_2$. That is opposite to the polarity marked for $v_O(t)$, so

$$ v_O(0^{+})=-I_SR_2 $$

**Final condition**

There is no supply in the circuit after the switch moves

$$ v_O(\infty)=0 $$

**Solve for $K_1$ and $K_2$**

$$ K_1=0 $$

$$ K_2=-I_SR_2 $$

**Thevenin resistance and time constant**

The inductor sees $R_1$ and $R_2$ in series

$$ R_{TH}=R_1+R_2 $$

$$ \tau=\frac{L}{R_{TH}}=\frac{L}{R_1+R_2} $$

**Answer**

$$ v_O(t)=-I_SR_2\exp\left(\frac{-t(R_1+R_2)}{L}\right) $$
````

`````
