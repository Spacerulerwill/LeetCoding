class Solution:
    def simplifyPath(self, path: str) -> str:
        split = [dir for dir in path.split("/") if len(dir) > 0 and not dir.isspace()]
        stack = []
        for folder in split:
            if folder == ".":
                continue
            if folder == "..":
                if len(stack) > 0:
                    stack.pop()
            else:
                stack.append(folder)
        return "/" + "/".join(stack)


if __name__ == "__main__":
    solution = Solution()
    assert solution.simplifyPath("/home/") == "/home"
    assert solution.simplifyPath("/home//foo/") == "/home/foo"
    assert (
        solution.simplifyPath("/home/user/Documents/../Pictures")
        == "/home/user/Pictures"
    )
    assert solution.simplifyPath("/../") == "/"
    assert solution.simplifyPath("/.../a/../b/c/../d/./") == "/.../b/d"
