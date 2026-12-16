# Nodes per second
The number of positions the engine searches in a given seconds.

This allows to see our overall search performance and validade, whether search modifications improve the search speed, lower it or keep it unchanged
# Puzzles solving suite
Allows to check the overall search quality.

If the engine is able to solve most or all of the puzzles in 1s, it means that good.

# Beta-Cutoff Rate (Advanced)
The percentage of Alpha-Beta cutoffs that happen on the **first move** searched at a node

Alpha-Beta is most effective when best or near best moves are evaluated first. Percentages lower than a given threshold show that our move ordering is not great