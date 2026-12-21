import collections
import functools
import operator
import heapq

with open("day1in.txt") as f:
    a = list(map(lambda r: r.strip(), f.readlines()))

print(
    functools.reduce(
        operator.mul,
        map(
            int,
            map(
                operator.itemgetter(0),
                heapq.nsmallest(
                    3,
                    collections.Counter(a).items(),
                    key=operator.itemgetter(1)
                )
            )
        )
    )
)
