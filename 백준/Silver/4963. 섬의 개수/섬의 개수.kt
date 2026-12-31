import java.io.*

fun main() {
    val br = BufferedReader(InputStreamReader(System.`in`))
    val out = StringBuilder()

    while (true) {
        val (w, h) = br.readLine().split(" ").map { it.toInt() }
        if (w == 0 && h == 0) break

        val grid = Array(h) { br.readLine().split(" ").map { it.toInt() == 1 }.toBooleanArray() }

        var res = 0

        val visited = Array(h) { BooleanArray(w) { false } }
        val dyx = arrayOf(
            Pair(1, 0),
            Pair(1, 1),
            Pair(0, 1),
            Pair(-1, 1),
            Pair(-1, 0),
            Pair(-1, -1),
            Pair(0, -1),
            Pair(1, -1)
        )

        for (i in 0..<h) {
            for (j in 0..<w) {
                if (!grid[i][j] || visited[i][j]) continue

                res++

                val q = ArrayDeque<Pair<Int, Int>>()

                visited[i][j] = true
                q.addFirst(Pair(i, j))

                while (q.isNotEmpty()) {
                    val (y, x) = q.removeLast()

                    for ((dy, dx) in dyx) {
                        val ny = y + dy
                        val nx = x + dx

                        if (ny !in 0..<h || nx !in 0..<w) continue
                        if (visited[ny][nx]) continue
                        if (!grid[ny][nx]) continue

                        visited[ny][nx] = true
                        q.addFirst(Pair(ny, nx))
                    }
                }
            }
        }

        out.append("${res}\n")
    }

    println(out.toString())

}