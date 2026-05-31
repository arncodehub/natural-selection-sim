# Natural Selection Simulator

## About

This project is a natural selection simulator, that simulates a population of **100** ducks.

It can be used to teach people about natural selection, as well as the related concept of evolution.

## Natural Selection

As time goes on, species naturally adapt to have traits that are better suited for survival in their environment. This is because of a process called [natural selection](https://en.wikipedia.org/wiki/Natural_selection).

*Why does natural selection occur?*

Individuals with good traits, traits that help them to survive, are statistically likely to have more offspring in the next generation compared to individuals with bad traits, traits that hurt their ability to survive. Since the individuals with good traits have disproportionately more offspring compared to the individuals with bad traits, on average, the next generation will have more individuals with good traits, and fewer individuals will bad traits. Over generations, the species as a whole, adapts to have better traits that help them to survive.

## How Does It Work

It simulates a species of ducks, in timesteps called generations. The generation counter goes from 1 to 2, then to 3, and so on. Each duck has genes, more specifically, a genotype that consists of two alleles. There are two different types of alleles the ducks can have: `D` and `d`. This means there are three distinct genotypes the ducks can have: `DD`, `Dd`, and `dd`. The `D` allele helps the ducks to escape from foxes, which eat the ducks. The `d` allele does not give the ducks any sort of advantage.

Below is a table showing the simulated chance of survival for the ducks depending on their genotype.

| DD | Dd | dd |
| --- | --- | --- |
| **90%** | **80%** | **70%** |

The simulator starts at Generation 1. Initially, there are **100** ducks, **10** of them with the genotype `DD`, and **90** of them with the genotype `dd`. They grow up, and they all survive or die according to their survival chance, which is based on their genotype.

Then, to make Generation 2, the survivors pair up randomly, and create offspring. If there is an odd number of survivors, a random one of them is left out. Each pair has at least two offspring, but they may end with more than two offspring. The offspring generation process is outlined below.

1. Each pair gets two offspring.
2. If there are now **100** offspring, the process stops here, and Generation 2 starts, otherwise the simulator proceeds to the next step.
3. A random pair gets another offspring.
4. Step 3 is repeated, until there are **100** offspring, which is when the process stops and Generation 2 starts.

The genotype of each offspring is based on the genotypes of both parents, and it is calculated using a [Punnett square](https://en.wikipedia.org/wiki/Punnett_square). The details of how Punnett squares work is confusing to explain, even with tables. Below are offspring genotype probabilities for every possible pair of parent genotypes. This is my best attempt at explaining Punnett squares, if you are confused, see [this video](https://youtu.be/PyP_5EgQBmE).

1. Both parents have genotype `dd`. In this case, **all** offspring will have genotype `dd`.
2. One parent has genotype `Dd` and the other parent has genotype `dd`. In this case, on average, **50%** of offspring will have genotype `Dd` and **50%** of offspring will have genotype `dd`.
3. One parent has genotype `DD` and the other parent has genotype `dd`. In this case, **all** offspring will have genotype `Dd`.
4. Both parents have genotype `Dd`. In this case, on average, **25%** of offspring will have genotype `DD`, **50%** of offspring will have genotype `Dd`, and **25%** of offspring will have genotype `dd`.
5. One parent has genotype `DD` and the other parent has genotype `Dd`. In this case, on average, **50%** of offspring will have genotype `DD` and **50%** of offspring will have genotype `Dd`.
6. Both parents have genotype `DD`. In this case, **all** offspring will have genotype `DD`.

This may seem needlessly complicated, but it is to cover all of the basics of how natural selection occurs in the real world. In this simulator, the ducks grow, and either live to have offspring, or get eaten by a fox. Their odds of survival are based on their genes, and if they survive, they pass down those genes according to the Punnett square.

## Expected Behavior

Over time, the percentage of ducks in the population with the `D` allele should increase, and the percentage of ducks in the population with the `d` allele should decrease. If you let the simulator run for a long time, a majority of the ducks may have the `DD` genotype, despite only **10%** of the initial duck population having the `DD` genotype. This is because the ducks with that genotype had the highest chance of survival, so they were selected, and took over the population.

However, when you run the simulation, the opposite may occur. The percentage of ducks with the `D` allele may fall to **0%** and never recover, leaving the percentage of ducks with the `d` allele stuck at **100%**. This is because my project, as well as nature, both have a lot of random chance. Alleles within a species, even if they are beneficial, can go extinct if the individuals with that allele get unlucky. I can only say that it is **most likely** that the percentage of ducks with the `D` allele will increase over time.

## Limitations

*What are the limitations of this simulator?*

1. Pairing is random in this simulator, which is not representative of nature.
2. The population is locked to **100** ducks, which is not representative of nature, where population sizes can vary over time.
3. This simulator only has a text interface, so the lack of a graphical user interface can make it less intuitive to understand what is going on.
4. There is only one way that ducks can die before making offspring, which is getting eaten by a fox. This lacks the nuance of complex ecosystem interactions that are present in nature.
5. All ducks that are not eaten by foxes, after making offspring, die at the end of their generation. This is not representative of nature, where animals may live several generations.
