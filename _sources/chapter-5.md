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

# A Sloppy Approach to Circuit Analysis

```{code-cell} ipython3
:tags: [remove-input, remove-output]
:load: includes/python_imports.py
```

```{epigraph}
Sometimes a desperate man does dumb things.

-- Angus MacGyver
```

```{code-cell} ipython3
:tags: [remove-input, remove-output]


with schemdraw.Drawing(file='sloppy-1.svg') as d:
    d += elm.SourceV().label('$V_S$')
    d += elm.Resistor().right().label('$R_1$\n$2~\Omega$')
    d.push()
    d += elm.Resistor().down().label('$R_2$\n$5~\Omega$')
    d.pop()
    d += elm.Line().right()
    d += elm.Resistor().down().label('$R_3$\n$4~\Omega$')
    d += elm.Line().left().length(6)
```

`````{admonition} Example

Find $V_S$ if $P_{R_2}=20~\text{W}$.

```{figure} sloppy-1.svg
---
height: 300px
name: sloppy-1
---
```

````{admonition} Solution
:class: tip, dropdown
$P_{R_2}$ and $R_2$ tells you what $V_{R_2}$ is from

$$
P_{R_2} = (V_{R_2})^2/R_2
$$

That tells us what $I_{R_2}$ and $I_{R_3}$ are, which tells us what $I_{R_1}$ is.

$I_{R_1}$ and $R_1$ tells us $V_{R_1}$, and KVL then tells us what $V_S$ is.

````

`````

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='sloppy-2.svg') as d:
    d += elm.Resistor().up().label('$6~\mathrm{k}\Omega$').label(['+','$V_{6k}$','-'], loc='bot')
    d += elm.Line().right()
    d.push()
    d += elm.SourceI().label('$1~mA$').down().reverse()
    d.pop()
    d += elm.Resistor().right().label('$3~\mathrm{k}\Omega$').label(['+','$V_{3k}$','-'], loc='bot')
    d.push()
    d += elm.Resistor().down().label('$4~\mathrm{k}\Omega$')
    d.pop()
    d += elm.Resistor().right().label('$4~\mathrm{k}\Omega$')
    d += elm.Resistor().down().label('$8~\mathrm{k}\Omega$')
    d += elm.Line().left().length(9)
```

`````{admonition} Example

Find $V_\text{6k}$ and $V_\text{3k}$.
```{figure} sloppy-2.svg
---
height: 300px
name: sloppy-2
---
```

````{admonition} Solution
:class: tip, dropdown
First, find the equivalent resistance of all the resistors, $R_{eq}$.

With the $1~\text{mA}$ current supply, that tells us $V_\text{6k}$.

$V_\text{3k}$ may then be found using $V_\text{6k}$ and the voltage divider equation using the equivalent resistance of the two $4~\text{k}\Omega$ resistors and the $8~\text{k}\Omega$ resistor.

````

`````

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='sloppy-3.svg') as d:
    d += elm.SourceI().label('$4~mA$').up()
    d += elm.Line().right()
    d.push()
    d += (R1 := elm.Resistor().down())
    d += elm.CurrentLabelInline(direction='in', ofst=0.3).at(R1.end).label('$I_x$')
    d.pop()
    d += elm.Line().right()
    d += elm.SourceControlledI().down().label('$3I_x$')
    d += elm.Line().left().length(6)
```

`````{admonition} Example

Find $I_x$.

```{figure} sloppy-3.svg
---
height: 300px
name: sloppy-3
---
```

````{admonition} Solution
:class: tip, dropdown
The current flowing into the top node is $4~\text{mA}$.  The current flowing out of the top node is $4 I_x$.

Using KCL, we can then find $I_x$.
````

`````

```{code-cell} ipython3
:tags: [remove-input, remove-output]

with schemdraw.Drawing(file='sloppy-4.svg') as d:
    d += elm.Battery().up().label('$5~V$').label('A', loc='right').reverse()
    d += elm.Resistor().right().label(['+', '$4~V$', '-'])
    d += elm.Battery().right().label('$3~V$').reverse()
    d += elm.Resistor().right().label(['-', '$6~V$', '+']).label('B', loc='right')
    d += elm.Resistor().down().label(['+', '$10~V$', '-'])
    d += elm.Line().left().length(9)
```

`````{admonition} Example

Find $V_{AB}$.

```{figure} sloppy-4.svg
---
height: 300px
name: sloppy-4
---
```

````{admonition} Solution
:class: tip, dropdown
Assuming the current flow is counter-clockwise, the voltage at $A$ with respect to $B$ is

$$
+6 +3 -4 = 5~\text{V}
$$
````

`````
