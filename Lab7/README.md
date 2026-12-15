# Lab 7: Behavior Trees with Python for Autonomous Agents
**Name:** Keshav Agrawal | **Roll No:** 24215213 | **Course:** BDA403-6N Agentic AI

A campus delivery robot controlled by a behavior tree built with `py_trees`. The robot recharges when the battery is low, picks up a parcel, moves to the staff room, delivers it, waits if an obstacle blocks the path, and returns to the dock when the job is done. No API key is needed.

## Folder contents
| Item | Purpose |
|------|---------|
| `Lab7_BehaviorTree_DeliveryRobot.ipynb` | All code for Tasks 1 to 5 |
| `outputs/behavior_tree.txt` | Tree diagram as text (Task 4) |
| `outputs/delivery_robot_tree.png` and `.svg` | Tree diagram as an image (Task 4) |
| `outputs/scenario_a_normal.txt` | Tick-by-tick output, normal delivery |
| `outputs/scenario_b_low_battery.txt` | Tick-by-tick output, low battery at the start |
| `outputs/scenario_c_obstacle.txt` | Tick-by-tick output, obstacle on the path |
| `outputs/scenario_summary.md` | Ticks needed in each scenario |
| `screenshots/` | Your screenshots (list in `screenshots/README.md`) |
| `requirements.txt` | Packages |

The files in `outputs/` come from running the notebook. Run it on your own computer and they are created again with the same results.

## Setup and run
1. Python 3.10 or later.
2. `pip install py_trees pydot pandas` (Graphviz is optional, only for the PNG image).
3. Open the notebook and run the cells from top to bottom. Each scenario takes a few seconds because the ticks are 0.5 s apart.

## Tree structure
```
Robot Brain (Selector)
├── Recharge If Low (Sequence)
│   ├── Inverter -> BatteryOK
│   └── GoToDock
├── Deliver Parcel (Sequence)
│   ├── ParcelAvailable
│   ├── OneShot -> PickParcel
│   ├── Retry -> Travel (Sequence)
│   │   ├── PathClear
│   │   └── MoveToDestination
│   └── DeliverParcel
└── Finish Job (Sequence)
    ├── Inverter -> ParcelAvailable
    └── ReturnToDock
```
The root Selector checks its children from left to right every tick and uses the first one that works, so recharging always has priority.

## Behaviours
| Type | Name | What it does |
|------|------|--------------|
| Condition | BatteryOK | SUCCESS if battery is 20% or more |
| Condition | ParcelAvailable | SUCCESS while a parcel still needs delivering |
| Condition | PathClear | SUCCESS if there is no obstacle |
| Action | GoToDock | Charges 25% per tick, RUNNING until 90% |
| Action | PickParcel | Picks up the parcel |
| Action | MoveToDestination | RUNNING for 3 ticks, uses 5% battery per tick |
| Action | DeliverParcel | Delivers the parcel |
| Action | ReturnToDock | Takes 2 ticks, uses 2% battery per tick |

## Blackboard keys
| Key | Meaning |
|-----|---------|
| `battery` | Battery percentage |
| `parcel_status` | `at_office`, `picked` or `delivered` |
| `obstacle` | True when the path is blocked |
| `position` | `dock`, `office`, `on_route` or `room` |
| `progress` | Steps of the trip completed |

All behaviours read and write these through py_trees blackboard clients. There are no global variables.

## Decorators
| Decorator | Where | Why |
|-----------|-------|-----|
| Inverter | Around `BatteryOK` | The recharge branch needs "battery is low", but `BatteryOK` says "battery is fine". The Inverter flips the result. It is also used for "no parcel left". |
| Retry (3 failures) | Around the Travel sequence | If the path is blocked, the robot waits and tries again instead of giving up at once. |
| OneShot | Around `PickParcel` | The parcel is picked only once, even if the delivery branch restarts after a recharge. |

## Tree diagram
![Behavior tree](outputs/delivery_robot_tree.png)

The text version is in `outputs/behavior_tree.txt`.

## Scenario results
| Scenario | What happened | Ticks to finish |
|----------|---------------|-----------------|
| a) Normal delivery | Pick, move 3 ticks, deliver, return to dock | 5 |
| b) Low battery at start (15%) | Charged to 90% first, then delivered | 8 |
| c) Obstacle on the path | Obstacle at tick 2 to 3, the robot waited, then continued | 7 |

## Comparison (150 to 200 words)
In scenario a, the robot went straight to the delivery branch. It picked up the parcel, moved for three ticks, delivered it, and then the last branch sent it back to the dock. It took 5 ticks. In scenario b, the battery started at 15%, so the first branch (recharge) won at the root selector. The robot charged for three ticks, and only then did the delivery branch run, so the job took 8 ticks. In scenario c, an obstacle appeared at tick 2. PathClear failed, and the Retry decorator made the robot wait instead of giving up. When the obstacle went away at tick 4, the robot carried on and finished in 7 ticks.

A behavior tree is easier to extend than a finite state machine because new behaviour is just a new branch or node. For example, a "wait for the lift" step can be added without touching the rest of the tree. In an FSM, every new state needs transitions to and from the existing states, and these grow quickly. A tree also checks its priorities on every tick, so a rule like low battery always comes first, and nodes like PathClear can be reused.

## Learnings
*Add 3 or 4 lines in your own words, for example: what Inverter, Retry and OneShot each did, what `memory=True` does on the recharge sequence, and what you saw in the tick output.*
