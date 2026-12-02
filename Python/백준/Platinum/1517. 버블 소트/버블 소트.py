import sys

input = sys.stdin.readline


def main():
  n = int(input())
  arr = list(map(int, input().split()))

  # (값, 원래 인덱스)로 정렬
  indexed = sorted((val, idx) for idx, val in enumerate(arr))

  size = 1
  while size < n:
    size <<= 1
  tree = [0] * (2 * size)

  def add(pos, delta):
    node = size + pos
    tree[node] += delta
    node >>= 1
    while node >= 1:
      tree[node] = tree[node << 1] + tree[(node << 1) | 1]
      node >>= 1

  def query(left, right):
    if left > right:
      return 0
    l = size + left
    r = size + right
    res = 0
    while l <= r:
      if l & 1:
        res += tree[l]
        l += 1
      if not (r & 1):
        res += tree[r]
        r -= 1
      l >>= 1
      r >>= 1
    return res

  ans = 0

  for _, idx in indexed:
    ans += query(idx + 1, n - 1)
    add(idx, 1)

  print(ans)


if __name__ == "__main__":
  main()