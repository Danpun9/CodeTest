import java.io.*

fun main() {
    val br = BufferedReader(InputStreamReader(System.`in`))
    val out = StringBuilder()

    val n = br.readLine()?.trim()?.toInt() ?: return
    if (n % 2 == 1) {
        out.append(0)
        print(out.toString())
        return
    }

    val dp = LongArray(n + 1)
    dp[0] = 1L
    if (n >= 2) dp[2] = 3L

    for (i in 4..n step 2) {
        dp[i] = 4L * dp[i - 2] - dp[i - 4]
    }

    out.append(dp[n])
    print(out.toString())
}