import { fetchPulls, PullRequest } from "./api";

const refreshSeconds = 30;

export function render(repo: any): void {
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
    })
}

render(new URLSearchParams(window.location.search).get("repo"));
