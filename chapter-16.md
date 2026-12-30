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

```{admonition} Steps for First-order Transient Analysis
- Find the initial condition.
- Find the final condition.
- Use the initial and final conditions to solve for $K_1$ and $K_2$.
- Find Thevenin resistance around the storage element (capacitor or inductor).
- Use Thevenin resistance to find $\tau$.
- Write time-domain voltage or current as $x(t)=K_1+K_2\exp(\frac{-t}{\tau})$.
```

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

````{admonition} Example

Write an expression for $v\tss{OUT}(t)$ for $t\geq 0$.

```{figure} step-capacitor-discharge.svg
---
height: 300px
name: step-capacitor-discharge
---
```


````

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

````{admonition} Example

Write an expression for $v\tss{OUT}(t)$ for $t\geq 0$.

```{figure} step-inductor-discharge.svg
---
height: 360px
name: step-inductor-discharge
---
```


````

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

````{admonition} Example

Write an expression for $v_C(t)$ for $t\geq 0$.

```{figure} step-capacitor-charge.svg
---
height: 300px
name: step-capacitor-charge
---
```


````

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

````{admonition} Example

Write an expression for $i\tss{O}(t)$ for $t\geq 0$.

```{figure} step-capacitor-symbolic.svg
---
height: 300px
name: step-capacitor-symbolic
---
```


````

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

````{admonition} Example

Write an expression for $v\tss{O}(t)$ for $t\geq 0$.

```{figure} step-inductor-symbolic.svg
---
height: 300px
name: step-inductor-symbolic
---
```


````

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

````{admonition} Example

Write an expression for $v\tss{O}(t)$ for $t\geq 0$.

```{figure} step-inductor-charge.svg
---
height: 300px
name: step-inductor-charge
---
```


````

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

````{admonition} Example

Write an expression for $v\tss{O}(t)$ for $t\geq 0$.

```{figure} step-two-supplies.svg
---
height: 400px
name: step-two-supplies
---
```


````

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

````{admonition} Example

Write an expression for $v\tss{O}(t)$ for $t\geq 0$.

```{figure} step-shorting-switch.svg
---
height: 300px
name: step-shorting-switch
---
```


````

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

````{admonition} Example

Write an expression for $i\tss{O}(t)$ for $t\geq 0$.

```{figure} step-inductor-current.svg
---
height: 300px
name: step-inductor-current
---
```


````
