import { fetchPulls, PullRequest } from "./api";

export function render(repo: string | null): void {
    if (!repo) {
        return
    }
    fetchPulls(repo).then((pulls: PullRequest[]) => {
        const list = document.getElementById("pulls")
        if (list) {
            // textContent: a pull request title must never be read as HTML
            list.replaceChildren(...pulls.map((pull) => {
                const item = document.createElement("li")
                item.textContent = `${pull.title} (${pull.suggestions.join(", ")})`
                return item
            }))
        }
    }).catch((error: unknown) => {
        console.error(error)
        const list = document.getElementById("pulls")
        if (list) {
            const item = document.createElement("li")
            item.textContent = "Could not load the pull requests. Reload the page to try again."
            list.replaceChildren(item)
        }
    })
}

render(new URLSearchParams(window.location.search).get("repo"));
