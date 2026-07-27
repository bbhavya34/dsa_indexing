import re


def topic(
    title,
    category,
    summary,
    explanation,
    complexity,
    url,
    keywords,
    cpp,
    java,
    python,
    questions,
):
    return {
        "title": title,
        "category": category,
        "summary": summary,
        "explanation": explanation,
        "complexity": complexity,
        "url": url,
        "keywords": keywords,
        "code": {"cpp": cpp.strip(), "java": java.strip(), "python": python.strip()},
        "questions": questions,
    }


DSA_LIBRARY = [
    topic(
        "Arrays",
        "Data structures",
        "Contiguous storage with constant-time indexed access.",
        """An array stores elements in contiguous memory, so an index can be translated directly into an address. This makes reading or updating an element extremely fast and gives arrays excellent cache performance.

The trade-off is that inserting or deleting near the beginning requires shifting later elements. Dynamic arrays such as C++ vector, Java ArrayList, and Python list automatically grow their backing storage when needed.""",
        "Access O(1) · Search O(n) · Insert/Delete O(n) · Space O(n)",
        "https://en.wikipedia.org/wiki/Array_(data_structure)",
        "array list indexing traversal contiguous memory two sum prefix",
        r"""
#include <iostream>
#include <vector>
using namespace std;

int linearSearch(const vector<int>& values, int target) {
    for (int i = 0; i < static_cast<int>(values.size()); ++i)
        if (values[i] == target) return i;
    return -1;
}

int main() {
    vector<int> values{4, 8, 15, 16, 23, 42};
    cout << linearSearch(values, 23) << '\n';
}
""",
        r"""
import java.util.*;

class Main {
    static int linearSearch(int[] values, int target) {
        for (int i = 0; i < values.length; i++)
            if (values[i] == target) return i;
        return -1;
    }

    public static void main(String[] args) {
        int[] values = {4, 8, 15, 16, 23, 42};
        System.out.println(linearSearch(values, 23));
    }
}
""",
        r"""
def linear_search(values, target):
    for index, value in enumerate(values):
        if value == target:
            return index
    return -1

values = [4, 8, 15, 16, 23, 42]
print(linear_search(values, 23))
""",
        [
            ("Two Sum", "Easy", "https://leetcode.com/problems/two-sum/"),
            ("Best Time to Buy and Sell Stock", "Easy", "https://leetcode.com/problems/best-time-to-buy-and-sell-stock/"),
            ("Product of Array Except Self", "Medium", "https://leetcode.com/problems/product-of-array-except-self/"),
        ],
    ),
    topic(
        "Stacks",
        "Data structures",
        "Last-in, first-out storage for parsing, recursion, and undo.",
        """A stack is a LIFO structure: the most recently added value is the first one removed. Push, pop, and peek operate only at the top, which keeps each core operation constant time.

Stacks model nested work naturally. They power function call frames, expression parsing, depth-first search, browser history, and monotonic-stack solutions where unresolved items wait for a later answer.""",
        "Push O(1) · Pop O(1) · Peek O(1) · Space O(n)",
        "https://en.wikipedia.org/wiki/Stack_(abstract_data_type)",
        "stack lifo push pop peek parentheses monotonic recursion",
        r"""
#include <iostream>
#include <vector>
#include <stdexcept>
using namespace std;

class Stack {
    vector<int> data;
public:
    void push(int value) { data.push_back(value); }
    void pop() { if (!data.empty()) data.pop_back(); }
    int peek() const {
        if (data.empty()) throw runtime_error("empty stack");
        return data.back();
    }
    bool empty() const { return data.empty(); }
};

int main() {
    Stack stack;
    stack.push(1); stack.push(2); stack.push(3);
    cout << stack.peek() << '\n';
    stack.pop();
    cout << stack.peek() << '\n';
}
""",
        r"""
import java.util.ArrayList;
import java.util.EmptyStackException;

class IntStack {
    private final ArrayList<Integer> data = new ArrayList<>();

    void push(int value) { data.add(value); }
    void pop() { if (!data.isEmpty()) data.remove(data.size() - 1); }
    int peek() {
        if (data.isEmpty()) throw new EmptyStackException();
        return data.get(data.size() - 1);
    }
    boolean isEmpty() { return data.isEmpty(); }
}

class Main {
    public static void main(String[] args) {
        IntStack stack = new IntStack();
        stack.push(1); stack.push(2); stack.push(3);
        System.out.println(stack.peek());
        stack.pop();
        System.out.println(stack.peek());
    }
}
""",
        r"""
class Stack:
    def __init__(self):
        self._data = []

    def push(self, value):
        self._data.append(value)

    def pop(self):
        if self._data:
            self._data.pop()

    def peek(self):
        if not self._data:
            raise IndexError("empty stack")
        return self._data[-1]

stack = Stack()
stack.push(1); stack.push(2); stack.push(3)
print(stack.peek())
stack.pop()
print(stack.peek())
""",
        [
            ("Valid Parentheses", "Easy", "https://leetcode.com/problems/valid-parentheses/"),
            ("Min Stack", "Medium", "https://leetcode.com/problems/min-stack/"),
            ("Daily Temperatures", "Medium", "https://leetcode.com/problems/daily-temperatures/"),
        ],
    ),
    topic(
        "Queues",
        "Data structures",
        "First-in, first-out storage for scheduling and level-order traversal.",
        """A queue is FIFO: values leave in the same order they entered. Enqueue adds at the rear, while dequeue removes from the front. A deque or circular buffer avoids the costly shifting caused by removing index zero from a basic array.

Queues are essential when work must remain fair or ordered. Breadth-first search, task scheduling, message processing, and streaming systems all rely on this behavior.""",
        "Enqueue O(1) · Dequeue O(1) · Front O(1) · Space O(n)",
        "https://en.wikipedia.org/wiki/Queue_(abstract_data_type)",
        "queue fifo enqueue dequeue bfs circular buffer scheduling",
        r"""
#include <iostream>
#include <deque>
using namespace std;

class Queue {
    deque<int> data;
public:
    void enqueue(int value) { data.push_back(value); }
    void dequeue() { if (!data.empty()) data.pop_front(); }
    int front() const { return data.front(); }
    bool empty() const { return data.empty(); }
};

int main() {
    Queue queue;
    queue.enqueue(10); queue.enqueue(20);
    cout << queue.front() << '\n';
    queue.dequeue();
    cout << queue.front() << '\n';
}
""",
        r"""
import java.util.ArrayDeque;
import java.util.Deque;

class Main {
    public static void main(String[] args) {
        Deque<Integer> queue = new ArrayDeque<>();
        queue.offer(10);
        queue.offer(20);
        System.out.println(queue.peek());
        queue.poll();
        System.out.println(queue.peek());
    }
}
""",
        r"""
from collections import deque

queue = deque()
queue.append(10)
queue.append(20)
print(queue[0])
queue.popleft()
print(queue[0])
""",
        [
            ("Implement Queue using Stacks", "Easy", "https://leetcode.com/problems/implement-queue-using-stacks/"),
            ("Number of Recent Calls", "Easy", "https://leetcode.com/problems/number-of-recent-calls/"),
            ("Design Circular Queue", "Medium", "https://leetcode.com/problems/design-circular-queue/"),
        ],
    ),
    topic(
        "Linked lists",
        "Data structures",
        "Node-based sequences with efficient local insertion and removal.",
        """A linked list stores each value in a node that points to the next node. Nodes need not be contiguous, so insertion or deletion is constant time once the correct position is known.

Unlike arrays, linked lists do not support constant-time indexing. Traversal is sequential, and pointer updates require care around empty lists, the head, and the tail.""",
        "Access/Search O(n) · Insert/Delete at head O(1) · Space O(n)",
        "https://en.wikipedia.org/wiki/Linked_list",
        "linked list node pointer reverse cycle singly doubly",
        r"""
#include <iostream>
using namespace std;

struct Node {
    int value;
    Node* next;
};

Node* reverse(Node* head) {
    Node* previous = nullptr;
    while (head) {
        Node* next = head->next;
        head->next = previous;
        previous = head;
        head = next;
    }
    return previous;
}

int main() {
    Node c{3, nullptr}, b{2, &c}, a{1, &b};
    for (Node* node = reverse(&a); node; node = node->next)
        cout << node->value << ' ';
}
""",
        r"""
class Node {
    int value;
    Node next;
    Node(int value, Node next) { this.value = value; this.next = next; }
}

class Main {
    static Node reverse(Node head) {
        Node previous = null;
        while (head != null) {
            Node next = head.next;
            head.next = previous;
            previous = head;
            head = next;
        }
        return previous;
    }

    public static void main(String[] args) {
        Node head = new Node(1, new Node(2, new Node(3, null)));
        for (Node node = reverse(head); node != null; node = node.next)
            System.out.print(node.value + " ");
    }
}
""",
        r"""
class Node:
    def __init__(self, value, next_node=None):
        self.value = value
        self.next = next_node

def reverse(head):
    previous = None
    while head:
        next_node = head.next
        head.next = previous
        previous = head
        head = next_node
    return previous

head = Node(1, Node(2, Node(3)))
head = reverse(head)
while head:
    print(head.value, end=" ")
    head = head.next
""",
        [
            ("Reverse Linked List", "Easy", "https://leetcode.com/problems/reverse-linked-list/"),
            ("Merge Two Sorted Lists", "Easy", "https://leetcode.com/problems/merge-two-sorted-lists/"),
            ("Linked List Cycle", "Easy", "https://leetcode.com/problems/linked-list-cycle/"),
        ],
    ),
    topic(
        "Binary search trees",
        "Trees",
        "Ordered binary trees supporting efficient lookup and updates.",
        """A binary search tree keeps smaller keys in the left subtree and larger keys in the right subtree. This ordering discards half of the remaining search region at every level when the tree is balanced.

An unbalanced insertion order can turn the tree into a chain and degrade operations to linear time. Self-balancing variants such as AVL and red-black trees preserve logarithmic height.""",
        "Search/Insert/Delete O(log n) average, O(n) worst · Space O(n)",
        "https://en.wikipedia.org/wiki/Binary_search_tree",
        "binary search tree bst insertion deletion traversal inorder validate",
        r"""
#include <iostream>
using namespace std;

struct Node { int value; Node *left = nullptr, *right = nullptr; };

Node* insert(Node* root, int value) {
    if (!root) return new Node{value};
    if (value < root->value) root->left = insert(root->left, value);
    else if (value > root->value) root->right = insert(root->right, value);
    return root;
}

bool search(Node* root, int value) {
    if (!root) return false;
    if (root->value == value) return true;
    return search(value < root->value ? root->left : root->right, value);
}

int main() {
    Node* root = nullptr;
    for (int value : {8, 3, 10, 1, 6}) root = insert(root, value);
    cout << search(root, 6) << '\n';
}
""",
        r"""
class Node {
    int value;
    Node left, right;
    Node(int value) { this.value = value; }
}

class Main {
    static Node insert(Node root, int value) {
        if (root == null) return new Node(value);
        if (value < root.value) root.left = insert(root.left, value);
        else if (value > root.value) root.right = insert(root.right, value);
        return root;
    }

    static boolean search(Node root, int value) {
        if (root == null) return false;
        if (root.value == value) return true;
        return search(value < root.value ? root.left : root.right, value);
    }

    public static void main(String[] args) {
        Node root = null;
        for (int value : new int[]{8, 3, 10, 1, 6}) root = insert(root, value);
        System.out.println(search(root, 6));
    }
}
""",
        r"""
class Node:
    def __init__(self, value):
        self.value, self.left, self.right = value, None, None

def insert(root, value):
    if not root:
        return Node(value)
    if value < root.value:
        root.left = insert(root.left, value)
    elif value > root.value:
        root.right = insert(root.right, value)
    return root

def search(root, value):
    if not root:
        return False
    if root.value == value:
        return True
    return search(root.left if value < root.value else root.right, value)

root = None
for value in [8, 3, 10, 1, 6]:
    root = insert(root, value)
print(search(root, 6))
""",
        [
            ("Validate Binary Search Tree", "Medium", "https://leetcode.com/problems/validate-binary-search-tree/"),
            ("Kth Smallest Element in a BST", "Medium", "https://leetcode.com/problems/kth-smallest-element-in-a-bst/"),
            ("Lowest Common Ancestor of a BST", "Medium", "https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/"),
        ],
    ),
    topic(
        "Graph traversal",
        "Graph algorithms",
        "Breadth-first and depth-first exploration of vertices and edges.",
        """Graphs represent relationships with vertices and edges. Breadth-first search uses a queue to explore level by level, giving shortest paths in an unweighted graph. Depth-first search uses recursion or a stack to explore one branch before backtracking.

An adjacency list is usually the best representation for sparse graphs because traversal touches each vertex and edge once. A visited set prevents cycles from causing repeated work.""",
        "BFS/DFS O(V + E) time · O(V + E) storage",
        "https://en.wikipedia.org/wiki/Graph_traversal",
        "graph bfs dfs breadth depth vertex edge adjacency traversal islands",
        r"""
#include <iostream>
#include <queue>
#include <vector>
using namespace std;

void bfs(const vector<vector<int>>& graph, int start) {
    vector<bool> seen(graph.size());
    queue<int> pending;
    pending.push(start); seen[start] = true;
    while (!pending.empty()) {
        int node = pending.front(); pending.pop();
        cout << node << ' ';
        for (int next : graph[node])
            if (!seen[next]) { seen[next] = true; pending.push(next); }
    }
}

int main() {
    vector<vector<int>> graph{{1, 2}, {0, 3}, {0, 3}, {1, 2}};
    bfs(graph, 0);
}
""",
        r"""
import java.util.*;

class Main {
    static void bfs(List<List<Integer>> graph, int start) {
        boolean[] seen = new boolean[graph.size()];
        Queue<Integer> pending = new ArrayDeque<>();
        pending.offer(start); seen[start] = true;
        while (!pending.isEmpty()) {
            int node = pending.poll();
            System.out.print(node + " ");
            for (int next : graph.get(node))
                if (!seen[next]) { seen[next] = true; pending.offer(next); }
        }
    }

    public static void main(String[] args) {
        List<List<Integer>> graph = List.of(
            List.of(1, 2), List.of(0, 3), List.of(0, 3), List.of(1, 2));
        bfs(graph, 0);
    }
}
""",
        r"""
from collections import deque

def bfs(graph, start):
    seen = {start}
    pending = deque([start])
    while pending:
        node = pending.popleft()
        print(node, end=" ")
        for neighbor in graph[node]:
            if neighbor not in seen:
                seen.add(neighbor)
                pending.append(neighbor)

graph = [[1, 2], [0, 3], [0, 3], [1, 2]]
bfs(graph, 0)
""",
        [
            ("Number of Islands", "Medium", "https://leetcode.com/problems/number-of-islands/"),
            ("Clone Graph", "Medium", "https://leetcode.com/problems/clone-graph/"),
            ("Course Schedule", "Medium", "https://leetcode.com/problems/course-schedule/"),
        ],
    ),
    topic(
        "Binary search",
        "Searching",
        "Logarithmic search over a sorted sequence.",
        """Binary search compares the target with the middle element of a sorted range. Each comparison discards the half that cannot contain the target, reducing the search space from n elements to one in logarithmic steps.

Most binary-search bugs come from interval conventions and boundary updates. Decide whether the right bound is inclusive, then keep that invariant consistent throughout the loop.""",
        "Search O(log n) · Iterative space O(1)",
        "https://en.wikipedia.org/wiki/Binary_search_algorithm",
        "binary search sorted lower bound rotated array logarithmic",
        r"""
#include <iostream>
#include <vector>
using namespace std;

int binarySearch(const vector<int>& values, int target) {
    int left = 0, right = static_cast<int>(values.size()) - 1;
    while (left <= right) {
        int middle = left + (right - left) / 2;
        if (values[middle] == target) return middle;
        if (values[middle] < target) left = middle + 1;
        else right = middle - 1;
    }
    return -1;
}

int main() {
    cout << binarySearch({2, 5, 8, 12, 16, 23}, 12) << '\n';
}
""",
        r"""
class Main {
    static int binarySearch(int[] values, int target) {
        int left = 0, right = values.length - 1;
        while (left <= right) {
            int middle = left + (right - left) / 2;
            if (values[middle] == target) return middle;
            if (values[middle] < target) left = middle + 1;
            else right = middle - 1;
        }
        return -1;
    }

    public static void main(String[] args) {
        System.out.println(binarySearch(new int[]{2, 5, 8, 12, 16, 23}, 12));
    }
}
""",
        r"""
def binary_search(values, target):
    left, right = 0, len(values) - 1
    while left <= right:
        middle = left + (right - left) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1
    return -1

print(binary_search([2, 5, 8, 12, 16, 23], 12))
""",
        [
            ("Binary Search", "Easy", "https://leetcode.com/problems/binary-search/"),
            ("Search in Rotated Sorted Array", "Medium", "https://leetcode.com/problems/search-in-rotated-sorted-array/"),
            ("Find Minimum in Rotated Sorted Array", "Medium", "https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/"),
        ],
    ),
    topic(
        "Dynamic programming",
        "Algorithm design",
        "Reuse overlapping subproblem answers to build an optimal solution.",
        """Dynamic programming applies when a problem has overlapping subproblems and optimal substructure. Memoization solves it top-down and caches answers; tabulation builds answers bottom-up from known base cases.

The central design step is choosing a state that captures exactly the information needed for the future. Once the state and transition are correct, many exponential recursive searches become polynomial.""",
        "Problem dependent · Coin change O(amount × coins) time, O(amount) space",
        "https://en.wikipedia.org/wiki/Dynamic_programming",
        "dynamic programming dp memoization tabulation coin change knapsack",
        r"""
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

int coinChange(const vector<int>& coins, int amount) {
    vector<int> dp(amount + 1, amount + 1);
    dp[0] = 0;
    for (int value = 1; value <= amount; ++value)
        for (int coin : coins)
            if (coin <= value) dp[value] = min(dp[value], dp[value - coin] + 1);
    return dp[amount] > amount ? -1 : dp[amount];
}

int main() {
    cout << coinChange({1, 2, 5}, 11) << '\n';
}
""",
        r"""
import java.util.Arrays;

class Main {
    static int coinChange(int[] coins, int amount) {
        int[] dp = new int[amount + 1];
        Arrays.fill(dp, amount + 1);
        dp[0] = 0;
        for (int value = 1; value <= amount; value++)
            for (int coin : coins)
                if (coin <= value) dp[value] = Math.min(dp[value], dp[value - coin] + 1);
        return dp[amount] > amount ? -1 : dp[amount];
    }

    public static void main(String[] args) {
        System.out.println(coinChange(new int[]{1, 2, 5}, 11));
    }
}
""",
        r"""
def coin_change(coins, amount):
    dp = [amount + 1] * (amount + 1)
    dp[0] = 0
    for value in range(1, amount + 1):
        for coin in coins:
            if coin <= value:
                dp[value] = min(dp[value], dp[value - coin] + 1)
    return -1 if dp[amount] > amount else dp[amount]

print(coin_change([1, 2, 5], 11))
""",
        [
            ("Climbing Stairs", "Easy", "https://leetcode.com/problems/climbing-stairs/"),
            ("Coin Change", "Medium", "https://leetcode.com/problems/coin-change/"),
            ("Longest Increasing Subsequence", "Medium", "https://leetcode.com/problems/longest-increasing-subsequence/"),
        ],
    ),
]


def search_library(query, limit=8):
    words = re.findall(r"[a-z0-9]+", query.lower())
    if not words:
        return []

    phrase = " ".join(words)
    ranked = []
    for item in DSA_LIBRARY:
        title = item["title"].lower()
        haystack = " ".join(
            (
                title,
                item["category"].lower(),
                item["summary"].lower(),
                item["explanation"].lower(),
                item["keywords"].lower(),
            )
        )
        matched = sum(word in haystack for word in words)
        if not matched:
            continue
        score = matched + (4 if phrase in title else 0)
        score += sum(2 for word in words if word in title)
        ranked.append((score, item))

    ranked.sort(key=lambda pair: (-pair[0], pair[1]["title"]))
    return [item for _, item in ranked[:limit]]
