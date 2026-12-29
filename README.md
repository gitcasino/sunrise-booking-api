  # Sunrise Repairs Booking API

  <p align="center">
    <img src="https://img.shields.io/badge/Python-24292f?style=flat-square&amp;logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAxMjggMTI4Ij48bGluZWFyR3JhZGllbnQgaWQ9InB5dGhvbi1vcmlnaW5hbC1hIiBncmFkaWVudFVuaXRzPSJ1c2VyU3BhY2VPblVzZSIgeDE9IjcwLjI1MiIgeTE9IjEyMzcuNDc2IiB4Mj0iMTcwLjY1OSIgeTI9IjExNTEuMDg5IiBncmFkaWVudFRyYW5zZm9ybT0ibWF0cml4KC41NjMgMCAwIC0uNTY4IC0yOS4yMTUgNzA3LjgxNykiPjxzdG9wIG9mZnNldD0iMCIgc3RvcC1jb2xvcj0iIzVBOUZENCIvPjxzdG9wIG9mZnNldD0iMSIgc3RvcC1jb2xvcj0iIzMwNjk5OCIvPjwvbGluZWFyR3JhZGllbnQ%2BPGxpbmVhckdyYWRpZW50IGlkPSJweXRob24tb3JpZ2luYWwtYiIgZ3JhZGllbnRVbml0cz0idXNlclNwYWNlT25Vc2UiIHgxPSIyMDkuNDc0IiB5MT0iMTA5OC44MTEiIHgyPSIxNzMuNjIiIHkyPSIxMTQ5LjUzNyIgZ3JhZGllbnRUcmFuc2Zvcm09Im1hdHJpeCguNTYzIDAgMCAtLjU2OCAtMjkuMjE1IDcwNy44MTcpIj48c3RvcCBvZmZzZXQ9IjAiIHN0b3AtY29sb3I9IiNGRkQ0M0IiLz48c3RvcCBvZmZzZXQ9IjEiIHN0b3AtY29sb3I9IiNGRkU4NzMiLz48L2xpbmVhckdyYWRpZW50PjxwYXRoIGZpbGw9InVybCgjcHl0aG9uLW9yaWdpbmFsLWEpIiBkPSJNNjMuMzkxIDEuOTg4Yy00LjIyMi4wMi04LjI1Mi4zNzktMTEuOCAxLjAwNy0xMC40NSAxLjg0Ni0xMi4zNDYgNS43MS0xMi4zNDYgMTIuODM3djkuNDExaDI0LjY5M3YzLjEzN0gyOS45NzdjLTcuMTc2IDAtMTMuNDYgNC4zMTMtMTUuNDI2IDEyLjUyMS0yLjI2OCA5LjQwNS0yLjM2OCAxNS4yNzUgMCAyNS4wOTYgMS43NTUgNy4zMTEgNS45NDcgMTIuNTE5IDEzLjEyNCAxMi41MTloOC40OTFWNjcuMjM0YzAtOC4xNTEgNy4wNTEtMTUuMzQgMTUuNDI2LTE1LjM0aDI0LjY2NWM2Ljg2NiAwIDEyLjM0Ni01LjY1NCAxMi4zNDYtMTIuNTQ4VjE1LjgzM2MwLTYuNjkzLTUuNjQ2LTExLjcyLTEyLjM0Ni0xMi44MzctNC4yNDQtLjcwNi04LjY0NS0xLjAyNy0xMi44NjYtMS4wMDh6TTUwLjAzNyA5LjU1N2MyLjU1IDAgNC42MzQgMi4xMTcgNC42MzQgNC43MjEgMCAyLjU5My0yLjA4MyA0LjY5LTQuNjM0IDQuNjktMi41NiAwLTQuNjMzLTIuMDk3LTQuNjMzLTQuNjktLjAwMS0yLjYwNCAyLjA3My00LjcyMSA0LjYzMy00LjcyMXoiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDAgMTAuMjYpIi8%2BPHBhdGggZmlsbD0idXJsKCNweXRob24tb3JpZ2luYWwtYikiIGQ9Ik05MS42ODIgMjguMzh2MTAuOTY2YzAgOC41LTcuMjA4IDE1LjY1NS0xNS40MjYgMTUuNjU1SDUxLjU5MWMtNi43NTYgMC0xMi4zNDYgNS43ODMtMTIuMzQ2IDEyLjU0OXYyMy41MTVjMCA2LjY5MSA1LjgxOCAxMC42MjggMTIuMzQ2IDEyLjU0NyA3LjgxNiAyLjI5NyAxNS4zMTIgMi43MTMgMjQuNjY1IDAgNi4yMTYtMS44MDEgMTIuMzQ2LTUuNDIzIDEyLjM0Ni0xMi41NDd2LTkuNDEySDYzLjkzOHYtMy4xMzhoMzcuMDEyYzcuMTc2IDAgOS44NTItNS4wMDUgMTIuMzQ4LTEyLjUxOSAyLjU3OC03LjczNSAyLjQ2Ny0xNS4xNzQgMC0yNS4wOTYtMS43NzQtNy4xNDUtNS4xNjEtMTIuNTIxLTEyLjM0OC0xMi41MjFoLTkuMjY4ek03Ny44MDkgODcuOTI3YzIuNTYxIDAgNC42MzQgMi4wOTcgNC42MzQgNC42OTIgMCAyLjYwMi0yLjA3NCA0LjcxOS00LjYzNCA0LjcxOS0yLjU1IDAtNC42MzMtMi4xMTctNC42MzMtNC43MTkgMC0yLjU5NSAyLjA4My00LjY5MiA0LjYzMy00LjY5MnoiIHRyYW5zZm9ybT0idHJhbnNsYXRlKDAgMTAuMjYpIi8%2BPHJhZGlhbEdyYWRpZW50IGlkPSJweXRob24tb3JpZ2luYWwtYyIgY3g9IjE4MjUuNjc4IiBjeT0iNDQ0LjQ1IiByPSIyNi43NDMiIGdyYWRpZW50VHJhbnNmb3JtPSJtYXRyaXgoMCAtLjI0IC0xLjA1NSAwIDUzMi45NzkgNTU3LjU3NikiIGdyYWRpZW50VW5pdHM9InVzZXJTcGFjZU9uVXNlIj48c3RvcCBvZmZzZXQ9IjAiIHN0b3AtY29sb3I9IiNCOEI4QjgiIHN0b3Atb3BhY2l0eT0iLjQ5OCIvPjxzdG9wIG9mZnNldD0iMSIgc3RvcC1jb2xvcj0iIzdGN0Y3RiIgc3RvcC1vcGFjaXR5PSIwIi8%2BPC9yYWRpYWxHcmFkaWVudD48cGF0aCBvcGFjaXR5PSIuNDQ0IiBmaWxsPSJ1cmwoI3B5dGhvbi1vcmlnaW5hbC1jKSIgZD0iTTk3LjMwOSAxMTkuNTk3YzAgMy41NDMtMTQuODE2IDYuNDE2LTMzLjA5MSA2LjQxNi0xOC4yNzYgMC0zMy4wOTItMi44NzMtMzMuMDkyLTYuNDE2IDAtMy41NDQgMTQuODE1LTYuNDE3IDMzLjA5Mi02LjQxNyAxOC4yNzUgMCAzMy4wOTEgMi44NzIgMzMuMDkxIDYuNDE3eiIvPjwvc3ZnPgo%3D" alt="Python" height="20">
    <img src="https://img.shields.io/badge/FastAPI-24292f?style=flat-square&amp;logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyBmaWxsPSIjMDA5Njg4IiByb2xlPSJpbWciIHZpZXdCb3g9IjAgMCAyNCAyNCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48dGl0bGU%2BRmFzdEFQSTwvdGl0bGU%2BPHBhdGggZD0iTTEyIC4wMzg3QzUuMzcyOS4wMzg0LjAwMDMgNS4zOTMxIDAgMTEuOTk4OGMtLjAwMSA2LjYwNjYgNS4zNzIgMTEuOTYyOCAxMiAxMS45NjI1IDYuNjI4LjAwMDMgMTIuMDAxLTUuMzU1OSAxMi0xMS45NjI1LS4wMDAzLTYuNjA1Ny01LjM3MjktMTEuOTYwNC0xMi0xMS45Nm0tLjgyOSA1LjQxNTNoNy41NWwtNy41ODA1IDUuMzI4NGg1LjE4MjhMNS4yNzkgMTguNTQzNnEyLjk0NjYtNi41NDQ0IDUuODkyLTEzLjA4OTYiLz48L3N2Zz4%3D" alt="FastAPI" height="20">
    <img src="https://img.shields.io/badge/SQLite-24292f?style=flat-square&amp;logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB2aWV3Qm94PSIwIDAgMTI4IDEyOCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48ZGVmcz48bGluZWFyR3JhZGllbnQgaWQ9InNxbGl0ZS1vcmlnaW5hbC1hIiB4MT0iLTE1LjYxNSIgeDI9Ii02Ljc0MSIgeTE9Ii05LjEwOCIgeTI9Ii05LjEwOCIgZ3JhZGllbnRUcmFuc2Zvcm09InJvdGF0ZSg5MCAtOTAuNDg2IDY0LjYzNCkgc2NhbGUoOS4yNzEyKSIgZ3JhZGllbnRVbml0cz0idXNlclNwYWNlT25Vc2UiPjxzdG9wIHN0b3AtY29sb3I9IiM5NWQ3ZjQiIG9mZnNldD0iMCIvPjxzdG9wIHN0b3AtY29sb3I9IiMwZjdmY2MiIG9mZnNldD0iLjkyIi8%2BPHN0b3Agc3RvcC1jb2xvcj0iIzBmN2ZjYyIgb2Zmc2V0PSIxIi8%2BPC9saW5lYXJHcmFkaWVudD48L2RlZnM%2BPHBhdGggZD0iTTY5LjUgOTkuMTc2Yy0uMDU5LS43My0uMDk0LTEuMi0uMDk0LTEuMlM2Ny4yIDgzLjA4NyA2NC41NyA3OC42NDJjLS40MTQtLjcwNy4wNDMtMy41OTQgMS4yMDctNy44OC42OCAxLjE2OSAzLjU0IDYuMTkyIDQuMTE4IDcuODEuNjQ4IDEuODI0Ljc4IDIuMzQ3Ljc4IDIuMzQ3cy0xLjU3LTguMDgyLTQuMTQ0LTEyLjc5N2ExNjIuMjg2IDE2Mi4yODYgMCAwMTIuMDA0LTYuMjY1Yy45NzMgMS43MSAzLjMxMyA1Ljg1OSAzLjgyOCA3LjMuMTAyLjI5My4xOTIuNTQzLjI3Ljc3NC4wMjMtLjEzNy4wNS0uMjc0LjA3NC0uNDE0LS41OS0yLjUwNC0xLjc1LTYuODYtMy4zMzYtMTAuMDgyIDMuNTItMTguMzI4IDE1LjUzMS00Mi44MjQgMjcuODQtNTMuNzU0SDE2LjljLTUuMzg3IDAtOS43ODkgNC40MDYtOS43ODkgOS43ODl2ODguNTdjMCA1LjM4MyA0LjQwNiA5Ljc4OSA5Ljc5IDkuNzg5aDUyLjg5N2ExMTguNjU3IDExOC42NTcgMCAwMS0uMjk3LTE0LjY1MiIgZmlsbD0iIzBiN2ZjYyIvPjxwYXRoIGQ9Ik02NS43NzcgNzAuNzYyYy42OCAxLjE2OCAzLjU0IDYuMTg4IDQuMTE3IDcuODA5LjY0OSAxLjgyNC43ODEgMi4zNDcuNzgxIDIuMzQ3cy0xLjU3LTguMDgyLTQuMTQ0LTEyLjc5N2ExNjQuNTM1IDE2NC41MzUgMCAwMTIuMDA0LTYuMjdjLjg4NyAxLjU2NyAyLjkyMiA1LjE2OSAzLjY1MiA2Ljg3MmwuMDgyLS45NjFjLS42NDgtMi40OTYtMS42MzMtNS43NjYtMi44OTgtOC4zMjggMy4yNDItMTYuODcxIDEzLjY4LTM4Ljk3IDI0LjkyNi01MC44OThIMTYuODk5YTYuOTQgNi45NCAwIDAwLTYuOTM0IDYuOTMzdjgyLjExYzE3LjUyNy02LjczMSAzOC42NjQtMTIuODggNTYuODU1LTEyLjYxNC0uNjcyLTIuNjA1LTEuNDQxLTQuOTYtMi4yNS02LjMyNC0uNDE0LS43MDcuMDQzLTMuNTk3IDEuMjA3LTcuODc5IiBmaWxsPSJ1cmwoI3NxbGl0ZS1vcmlnaW5hbC1hKSIvPjxwYXRoIGQ9Ik0xMTUuOTUgMi43ODFjLTUuNS00LjkwNi0xMi4xNjQtMi45MzMtMTguNzM0IDIuODk5YTQ0LjM0NyA0NC4zNDcgMCAwMC0yLjkxNCAyLjg1OWMtMTEuMjUgMTEuOTI2LTIxLjY4NCAzNC4wMjMtMjQuOTI2IDUwLjg5NSAxLjI2MiAyLjU2MyAyLjI1IDUuODMyIDIuODk0IDguMzI4LjE2OC42NC4zMiAxLjI0Mi40NDIgMS43NTQuMjg1IDEuMjA3LjQzNyAxLjk5Ni40MzcgMS45OTZzLS4xMDEtLjM4My0uNTE1LTEuNTgyYy0uMDc4LS4yMy0uMTY4LS40ODQtLjI3LS43NzMtLjA0My0uMTI1LS4xMDUtLjI3NC0uMTcyLS40MzQtLjczNC0xLjcwMy0yLjc2NS01LjMwNS0zLjY1Ni02Ljg2Ny0uNzYyIDIuMjUtMS40MzcgNC4zNi0yLjAwNCA2LjI2NSAyLjU3OCA0LjcxNSA0LjE0OSAxMi43OTcgNC4xNDkgMTIuNzk3cy0uMTM3LS41MjMtLjc4Mi0yLjM0N2MtLjU3OC0xLjYyMS0zLjQ0MS02LjY0LTQuMTE3LTcuODA5LTEuMTY0IDQuMjgxLTEuNjI1IDcuMTcyLTEuMjA3IDcuODguODA5IDEuMzYyIDEuNTc0IDMuNzIyIDIuMjUgNi4zMjMgMS41MjQgNS44NjcgMi41ODYgMTMuMDEyIDIuNTg2IDEzLjAxMnMuMDMxLjQ2OS4wOTQgMS4yYTExOC42NTMgMTE4LjY1MyAwIDAwLjI5NyAxNC42NTFjLjUwNCA2LjExIDEuNDUzIDExLjM2MyAyLjY2NCAxNC4xNzJsLjgyOC0uNDQ5Yy0xLjc4MS01LjUzNS0yLjUwNC0xMi43OTMtMi4xODgtMjEuMTU2LjQ4LTEyLjc5MyAzLjQyMi0yOC4yMTUgOC44NTYtNDQuMjg5IDkuMTkxLTI0LjI3IDIxLjkzOC00My43MzggMzMuNjAyLTUzLjAzNS0xMC42MzMgOS42MDItMjUuMDIzIDQwLjY4NC0yOS4zMzIgNTIuMTk1LTQuODIgMTIuODkxLTguMjM4IDI0Ljk4NC0xMC4zMDEgMzYuNTc0IDMuNTUtMTAuODYzIDE1LjA0Ny0xNS41MyAxNS4wNDctMTUuNTNzNS42MzctNi45NTggMTIuMjI3LTE2Ljg4OGMtMy45NS45MDMtMTAuNDMgMi40NDItMTIuNTk4IDMuMzUyLTMuMiAxLjM0NC00LjA2NyAxLjgtNC4wNjcgMS44czEwLjM3MS02LjMxMiAxOS4yNy05LjE3MWMxMi4yMzQtMTkuMjcgMjUuNTYyLTQ2LjY0OCAxMi4xNDEtNTguNjIxIiBmaWxsPSIjMDAzOTU2Ii8%2BPC9zdmc%2BCg%3D%3D" alt="SQLite" height="20">
    <img src="https://img.shields.io/badge/SQLAlchemy-24292f?style=flat-square&amp;logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAxMjggMTI4Ij48cGF0aCBmaWxsPSIjMzMzIiBkPSJNOS4zOTQgNzIuOTk5Yy0uNzU5LS4xMjEtMi43MDEtLjYwNy00LjMxLTEuMDQ3bC0yLjkzLS44MiAxLjUwMy0yLjc2MiAxLjUwMi0yLjc2Mi0xLjIxNC0xLjUwM0MyLjIzIDYxLjk4LjAxNSA1Ny4zMjIgMCA1NS44MmMtLjAxNi0zLjUwNyA0LjUzNi04LjU5IDEwLjEyMS0xMS4zMjEgMy44NC0xLjg4MiA2Ljg5LTEuOTI3IDEwLjcxNC0uMTM2bDIuODgzIDEuMzUuODM1LTEuMTk5Yy40NTQtLjY1My44MzQtMS41MTcuODM0LTEuODk3IDAtLjM4LjM4LS43MTMuODM1LS43MTMuNDU1IDAgLjgzNC4xMi44MzQuMjU3IDAgLjMzNS0zLjM1MyA4LjgwMi0zLjU2NSA5LjAxNC0uMDkyLjA5LTEuMDAzLS4zMzMtMi4wMzUtLjk0LTIuOTEzLTEuNzE2LTYuNTctMi44NTQtOS40MDgtMi45My02LjYtLjE2Ny04Ljg5MyA2LjI4NC00LjIzMyAxMS45MjhsMS42MzggMS45ODkgNC40NzctMy42MjhjNS4wMjMtNC4wNTEgNS42LTQuMTQzIDkuNTE1LTEuNDQgNC40IDMuMDM0IDQuNDc2IDcuNjQ3LjIyNiAxMi40NzItMy43NjMgNC4yOTUtNy42MzEgNS40OC0xNC4yNzkgNC4zN3ptMTEuMjYtNC42MjhjMi4xODQtMS43MTQgMi4wMzMtNC44ODctLjMzNS03LjQwNi0yLjk3NC0zLjE1Ni0zLjg5OC0zLjAyLTkuMTM0IDEuMzUtNS4yMDYgNC4zNC01LjIzNiA0LjE3NC45ODYgNi4xNjIgNC4xMTIgMS4zMzUgNi42OTIgMS4yOSA4LjQ4My0uMTA2em00Mi4yNzcgMTYuNzIyYy0xLjQ4OC0uNTQ2LTUuNDk0LTIuMi04LjkyMy0zLjY4Ny05LjI1Ny00LjAzNy0xMC41NjItNC4xMTMtMTMuMzI0LS43NTktLjYzNy43NzQtMS4zMzUgMS4yNi0xLjUzMiAxLjA2My0uNTkzLS41OTMgMS4xNjgtMy40MyAzLjI5My01LjI5NiAxLjcyOS0xLjUxOCAyLjMwNS0xLjczIDQuMjE5LTEuNTE4IDEuMjEzLjEzNiA1LjI1IDEuNTQ4IDguOTY3IDMuMTI2IDguMzkyIDMuNTY2IDEwLjg1IDQuMzI1IDE0LjA1MyA0LjMyNSAzLjg5OSAwIDUuOTAzLTIuNzMxIDQuNjczLTYuMzU4LS4zMDMtLjkxLS4yMTMtMS4yMTUuMzk1LTEuMjE1IDEuMTM3IDAgMS43MTUgNC4yNS44OTYgNi42OTMtLjM1IDEuMDQ2LTEuMzY3IDIuNTMzLTIuMjYyIDMuMjc3LTEuMzM2IDEuMTIzLTIuMTg1IDEuMzY2LTQuNjkgMS4zNS0xLjY4NC0uMDE0LTQuMjc4LS40NTQtNS43NjYtMXpNNDEuMzA3IDcyLjEyYy0zLjQ0NS0xLjYxLTYuNTU2LTQuNjc1LTguMzQ3LTguMjU2LTIuODY3LTUuNzM2LTEuOTg4LTkuNDA4IDMuNDQ1LTE0LjM3IDQuNTY3LTQuMTc0IDguMzAxLTUuNzk4IDEzLjMyNS01Ljc5OCAzLjYyNSAwIDQuNC4xOTggNi43NSAxLjYzOSA1LjU3IDMuNDQ1IDYuOTUxIDEwLjAxNiAzLjU5OCAxNy4xNzctMy45MyA4LjQwOC0xMi4yMzEgMTIuNjQyLTE4Ljc3MSA5LjYwNnptMTEuNTMzLTMuOTkyYzIuNTc5LTEuMjc1IDQuMzU1LTcuMTYzIDMuNjI2LTEyLjA1LS45MS02LjAyMy05LjA1OS0xMC4xMzYtMTUuMDM4LTcuNTg2LTYuMTQ2IDIuNjI1LTYuMjM3IDkuNjItLjE5NyAxNS45MTggNC4yMTggNC40MTYgNy44NDUgNS41NyAxMS42MDkgMy43MTh6bTExLjcgNS4wOTljMC0uMjU5Ljk1NS0uNzEzIDIuMTM5LTEuMDAybDIuMTQtLjUzMi40NTUtNy43MDdjLjUtOC41MjkuMTM1LTE2LjkyMS0uNzktMTguMDQzLS4zMzQtLjM5Ni0xLjM1LS44ODItMi4yNzUtMS4wOTMtMy43NjMtLjgzNS0xLjI2LTEuNDEyIDYuMDQtMS40MTIgNy4yOTkgMCA5LjYyLjUzMiA2LjE0NSAxLjQxMi0yLjk5Ljc0NC0zLjAwNS43ODktMy4wMDUgMTIuOTU5IDAgNi43NTIuMjQzIDExLjgzNy41OTIgMTIuNDg5LjQ4Ni45MSAxLjIxNCAxLjEwNyA0LjAwNiAxLjEwNyA1Ljc2NiAwIDcuNzU0LTEuMzY1IDkuMzE4LTYuNDE5LjQ3LTEuNTE2IDEuNjg0LTEuMjQzIDEuMjU5LjI5LS4xOTguNzEyLS41MTUgMi44ODEtLjcxMyA0Ljg1NWwtLjM2NCAzLjU2Nkg3Ny4wMTNjLTYuODYgMC0xMi40NzMtLjIxMi0xMi40NzMtLjQ3eiIvPjxwYXRoIGZpbGw9IiNjYTI3MjciIGQ9Ik05Mi44NyA3Mi44NjJjMC0uNDU0LjQ0MS0uOTEgMS4xNjktMS4yNTkuOTcyLS40NTUgMS42MDgtMS40MTEgMy45MTUtNS45MTggMy42NTctNy4xMzEgOS40MjQtMTkuMzc4IDkuOTctMjEuMjE1LjQyNC0xLjM5Ni41MTYtMS40NzEgMi4wOTQtMS42NTMuOTEtLjEwNiAxLjY2OS0uMTY3IDEuNjg0LS4xMzcuMDE1LjAzIDEuMjc1IDIuNzkxIDIuODA4IDYuMTQ2IDEuNTE4IDMuMzUzIDQuNTY4IDkuNzI3IDYuNzgzIDE0LjE1OCAzLjcwMyA3LjQ1IDQuMTEzIDguMTE4IDUuMzU3IDguNzI0Ljc1OS4zNjUgMS4zNS45MjcgMS4zNSAxLjI2IDAgLjUzMS0uNjUyLjU5Mi02LjI2Ni41OTItNS42MyAwLTYuMjY4LS4wNi02LjI2OC0uNjA2IDAtLjM2NC40ODYtLjc1OSAxLjI1OS0xLjAxOC43MTQtLjIyNyAxLjI2LS42NTIgMS4yNi0uOTcgMC0uMzA0LS43NDQtMi4zMDctMS42NTUtNC40NDZsLTEuNjUzLTMuOWgtMTIuNTM1bC0xLjE5OCAyLjY0Yy0yLjI0NyA0Ljk0Ny0yLjI5MiA2LjExNi0uMTk4IDYuNjc2IDEuMDQ4LjI4OSAxLjMzNi41MTcgMS4yMTQuOTg3LS4xMzYuNTQ3LS42ODMuNjIyLTQuNjI4LjYyMi00LjIzNC4wMzEtNC40NjIgMC00LjQ2Mi0uNjgzem0yMC41NDctMTIuMjc2Yy4yMTItLjM3OS00LjUwNy0xMC42ODMtNC45NDYtMTAuNzktLjMyLS4wOS01LjIwNiA5Ljk4Ni01LjIwNiAxMC43NDQgMCAuMzggOS45MjUuNDI1IDEwLjE1Mi4wNDZ6Ii8%2BPC9zdmc%2BCg%3D%3D" alt="SQLAlchemy" height="20">
    <img src="https://img.shields.io/badge/Pydantic-24292f?style=flat-square&amp;logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIGZpbGw9Im5vbmUiIHZpZXdCb3g9IjAgMCAxMzguNCAxMjAiPjxwYXRoIGZpbGw9IiNlNTIwZTkiIGQ9Ik0xMzcuMzg1IDkwLjY1IDczLjUxNSAyLjA3NWMtMi4wMS0yLjc2NS02LjY0NS0yLjc2NS04LjYzNSAwTDEuMDEgOTAuNjVhNS4zMzUgNS4zMzUgMCAwIDAgMi42NSA4LjE3NWw2My44NyAyMC45MWguMDFhNS4zIDUuMyAwIDAgMCAzLjMgMGguMDFsNjMuODctMjAuOTFhNS4yOCA1LjI4IDAgMCAwIDMuNC0zLjQxNSA1LjI2IDUuMjYgMCAwIDAtLjc1LTQuNzZ6TTY5LjIgMTQuMjhsMjUuNiAzNS41MDUtMjMuOTQtNy44MzVjLS4xODUtLjA2LS4zOC0uMDUtLjU2NS0uMDk1YTMuNSAzLjUgMCAwIDAtLjU1LS4wOWMtLjE4NS0uMDI1LS4zNi0uMDk1LS41NDUtLjA5NXMtLjM1NS4wNy0uNTQuMDk1YTQgNCAwIDAgMC0uNTUuMDljLS4xOS4wMzUtLjM4NS4wMzUtLjU1NS4wOTVMNDMuNzYgNDkuNzRsLS4xNS4wNSAyNS42LTM1LjUxek0zMy4wMyA2NC40NWwyNy44Ny05LjEzIDIuOTc1LS45N3Y1Mi45OWwtNDkuOTctMTYuMzY1em00MS41IDQyLjg4VjU0LjM1bDMwLjg0NSAxMC4xTDEyNC41IDkwLjk2bC00OS45NzUgMTYuMzd6Ii8%2BPC9zdmc%2B" alt="Pydantic" height="20">
    <img src="https://img.shields.io/badge/Pytest-24292f?style=flat-square&amp;logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAxMjggMTI4Ij48cGF0aCBkPSJNMzEuNTEyIDMwLjM5OGg2MS4zMDRhMy4wMDYgMy4wMDYgMCAwMTAgNi4wMTJIMzEuNTEyYTMuMDA3IDMuMDA3IDAgMDEtMy4wMDQtMy4wMDQgMy4wMDggMy4wMDggMCAwMTMuMDA0LTMuMDA4em0wIDAiIGZpbGw9IiM2OTY5NjkiLz48cGF0aCBkPSJNMzIuMDQ3IDI0LjMySDQ0LjM3djIuODQ0SDMyLjA0N3ptMCAwIiBmaWxsPSIjMDA5ZmUzIi8%2BPHBhdGggZD0iTTQ4LjE2OCAyNC4zMmgxMi4zMjR2Mi44NDRINDguMTY4em0wIDAiIGZpbGw9IiNjN2QzMDIiLz48cGF0aCBkPSJNNjQuMDcgMjQuMzJoMTIuMzI4djIuODQ0SDY0LjA3em0wIDAiIGZpbGw9IiNmMDdlMTYiLz48cGF0aCBkPSJNNzkuOTEgMjQuMzJoMTIuMzI0djIuODQ0SDc5Ljkxem0wIDE1LjIyaDEyLjMyNHYyMC44MzVINzkuOTF6bTAgMCIgZmlsbD0iI2RmMjgxNSIvPjxwYXRoIGQ9Ik02NC4wNyAzOS41NGgxMi4zNTJ2MzMuODQ3SDY0LjA3em0wIDAiIGZpbGw9IiNmMDdlMTYiLz48cGF0aCBkPSJNNDguMTY4IDM5LjU0aDEyLjMyNHY1MC42OThINDguMTY4em0wIDAiIGZpbGw9IiNjN2QzMDIiLz48cGF0aCBkPSJNMzIuMDQ3IDM5LjU0SDQ0LjM3djYxLjc5MkgzMi4wNDd6bTAgMCIgZmlsbD0iIzAwOWZlMyIvPjwvc3ZnPgo%3D" alt="Pytest" height="20">
    <img src="https://img.shields.io/badge/uv-24292f?style=flat-square&amp;logo=data%3Aimage%2Fsvg%2Bxml%3Bbase64%2CPHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHZpZXdCb3g9IjAgMCAxMjggMTI4Ij48cGF0aCBmaWxsPSIjZGU1ZmU5IiBkPSJtMCAuNTY0LjI2OSA2My43MzIuMjE1IDUwLjk4NGMuMDMgNy4wNCA1Ljc2IDEyLjcyMyAxMi44IDEyLjY5M2w1MC45ODQtLjIxNSAzMS44NjYtLjEzNCAzLjI0LS4wMTRjNy4wMTktLjAzIDEyLjY5My01Ljg0NyAxMi42OTMtMTIuODY2aDUuODM4djEyLjc0NGwxMC4wOTUuMDAxTDEyNy40NjIuMDI3IDY4LjgzLjI3NGwuMjQ3IDUwLjc5N3YzMS44MDdINTguNjMzbC4yNDctMzEuNzY0TDU4LjYzMy4zMTdaIi8%2BPC9zdmc%2BCg%3D%3D" alt="uv" height="20">
  </p>

  ## Overview

  REST API for managing home-repair appointments : list
  available slots for a date, create bookings (with idempotent retries),
  and cancel bookings. Data is persisted in SQLite.

  ## Features

  - `GET /slots?date=YYYY-MM-DD`: list the available (not booked) slots for
    a date; missing dates are created from a fixed daily schedule (nine
    1-hour slots, 09:00–18:00).
  - `POST /bookings`: create a confirmed booking (201). Supported services:
    `AC`, `FRIDGE`, `WASHING_MACHINE`, `GEYSER`. Requires the
    `Idempotency-Key` request header; identical retries return the original
    booking (200); reusing a key with a different payload is a 409.
  - `DELETE /bookings/{booking_id}`: cancel a confirmed booking (200),
    releasing the slot so it is available for another booking.
  - Concurrency protection: at most one active (confirmed) booking per
    slot, enforced by a SQLite partial unique index; idempotency keys are
    unique, so concurrent identical requests resolve to one booking.

  ## Quick Start

  Prerequisites: Python 3.11+ and uv are required.

  ### Install uv

  Windows (PowerShell):

  ```powershell
  powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
  ```

  macOS and Linux (including Ubuntu, Debian, Arch and other distributions):

  ```bash
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

  Alternatively, install uv through your platform's supported package manager.
  See the [official uv installation documentation](https://docs.astral.sh/uv/getting-started/installation/).

  You may need to restart your terminal or reload your shell configuration
  before running `uv`. Verify the installation:

  ```bash
  uv --version
  ```

  ```bash
  uv sync
  ```

  ### To start the server (database defaults to ./sunrise_booking.db), run:

  ```bash
  uv run uvicorn sunrise_booking_api.main:app --reload
  ```

  ### To run the tests (uses a temporary database via tests/conftest.py), run:

  ```bash
  uv run pytest -q
  ```

  Dependencies are declared in `pyproject.toml` and locked in `uv.lock`;
  `uv sync` creates the `.venv` managed by uv. Set `DATABASE_PATH` to use
  a different database file.

  ## API Reference

  | Method | Endpoint | Purpose |
  |---|---|---|
  | GET | `/health` | Health check: `{"status": "ok"}` |
  | GET | `/slots?date=YYYY-MM-DD` | List available slots for a date |
  | POST | `/bookings` | Create a booking or replay an idempotent request (201 / 200) |
  | DELETE | `/bookings/{booking_id}` | Cancel a confirmed booking (200) |

  All error responses use a consistent JSON body:

  ```json
  {"error": {"code": "CONFLICT", "message": "Slot is already booked"}}
  ```

  ## Examples

  ### Health check

  ```bash
  curl "http://127.0.0.1:8000/health"
  ```

  ```json
  {"status": "ok"}
  ```

  ### List available slots

  ```bash
  curl "http://127.0.0.1:8000/slots?date=2026-12-01"
  ```

  ```json
  {"date":"2026-12-01","slots":[{"id":1,"date":"2026-12-01","start_time":"09:00:00","end_time":"10:00:00","available":true},{"id":2,"date":"2026-12-01","start_time":"10:00:00","end_time":"11:00:00","available":true},{"id":3,"date":"2026-12-01","start_time":"11:00:00","end_time":"12:00:00","available":true},{"id":4,"date":"2026-12-01","start_time":"12:00:00","end_time":"13:00:00","available":true},{"id":5,"date":"2026-12-01","start_time":"13:00:00","end_time":"14:00:00","available":true},{"id":6,"date":"2026-12-01","start_time":"14:00:00","end_time":"15:00:00","available":true},{"id":7,"date":"2026-12-01","start_time":"15:00:00","end_time":"16:00:00","available":true},{"id":8,"date":"2026-12-01","start_time":"16:00:00","end_time":"17:00:00","available":true},{"id":9,"date":"2026-12-01","start_time":"17:00:00","end_time":"18:00:00","available":true}]}
  ```

  ### Create a booking

  ```bash
  curl -X POST "http://127.0.0.1:8000/bookings" -H "Content-Type: application/json" \
    -H "Idempotency-Key: demo-booking-001" \
    -d '{"slot_id":1,"service":"AC","customer_name":"Asha","phone":"5550000000"}'
  ```

  ```json
  {"id":1,"slot_id":1,"service":"AC","customer_name":"Asha","phone":"5550000000","status":"confirmed","idempotency_key":"demo-booking-001","request_fingerprint":"a328037e1cdb2fdcdee775655b4368efbd052a9e28854ed3b083062faa0f7e4c","created_at":"2026-12-28T17:49:46.073951","cancelled_at":null}
  ```

  ### Idempotent retry

  The `Idempotency-Key` header prevents duplicate bookings when a client retries a request because of a network failure.

  **1. Same key + same payload**

  Repeating the original request with `Idempotency-Key: demo-booking-001` and the exact same JSON payload returns HTTP `200 OK` with the original booking.

  ```bash
  curl -s -X POST "http://127.0.0.1:8000/bookings" \
    -H "Content-Type: application/json" \
    -H "Idempotency-Key: demo-booking-001" \
    -d '{"slot_id":1,"service":"AC","customer_name":"Asha","phone":"5550000000"}'
  ```

  ```json
  {"id":1,"slot_id":1,"service":"AC","customer_name":"Asha","phone":"5550000000","status":"confirmed","idempotency_key":"demo-booking-001","request_fingerprint":"a328037e1cdb2fdcdee775655b4368efbd052a9e28854ed3b083062faa0f7e4c","created_at":"2026-12-28T17:49:46.073951","cancelled_at":null}
  ```

  The original booking is returned without creating another record. Its status remains confirmed because the booking has not been cancelled.

  **2. Same key + different payload**

  Reusing `demo-booking-001` with a different request payload returns HTTP `409 Conflict`.

  ```bash
  curl -s -X POST "http://127.0.0.1:8000/bookings" \
    -H "Content-Type: application/json" \
    -H "Idempotency-Key: demo-booking-001" \
    -d '{"slot_id":2,"service":"AC","customer_name":"Asha","phone":"5550000000"}'
  ```

  ```json
  {"error":{"code":"CONFLICT","message":"Idempotency key reused with a different payload"}}
  ```

  **3. Different key + already occupied slot**

  Submitting the same slot with a new idempotency key returns HTTP `409 Conflict`.

  ```bash
  curl -s -X POST "http://127.0.0.1:8000/bookings" \
    -H "Content-Type: application/json" \
    -H "Idempotency-Key: demo-booking-003" \
    -d '{"slot_id":1,"service":"AC","customer_name":"Asha","phone":"5550000000"}'
  ```

  ```json
  {"error":{"code":"CONFLICT","message":"Slot is already booked"}}
  ```

  This prevents a second booking from being created for an already occupied slot.

  ### Cancel a booking

  ```bash
  curl -s -X DELETE "http://127.0.0.1:8000/bookings/1"
  ```

  ```json
  {"id":1,"slot_id":1,"service":"AC","customer_name":"Asha","phone":"5550000000","status":"cancelled","idempotency_key":"demo-booking-001","request_fingerprint":"a328037e1cdb2fdcdee775655b4368efbd052a9e28854ed3b083062faa0f7e4c","created_at":"2026-12-28T17:49:46.073951","cancelled_at":"2026-12-28T17:49:46.130279"}
  ```

  ### Invalid input / validation error

  Missing `phone` (with the `Idempotency-Key` header present):

  ```json
  {"error":{"code":"VALIDATION_ERROR","message":"Request validation failed"}}
  ```

  (status 422)

  ### Conflict when booking an occupied slot

  ```json
  {"error":{"code":"CONFLICT","message":"Slot is already booked"}}
  ```

  (status 409)

  ## Concurrency and Data Integrity

  - At most one **confirmed** booking per slot: enforced by the SQLite
    partial unique index `uq_bookings_slot_id_active`
    (`UNIQUE ... ON bookings (slot_id) WHERE status = 'confirmed'`).
    Concurrent requests with different keys targeting one slot produce
    exactly one 201 and the rest 409.
  - Idempotency keys are unique (`uq_bookings_idempotency_key`), so
    concurrent identical requests produce exactly one booking; the
    retries return that booking (HTTP 200).
  - Booking creation is a single transaction; key, fingerprint, and booking
    are persisted atomically.
  - Foreign keys are enforced (`PRAGMA foreign_keys = ON` on every
    connection).

  ## Testing

  ```bash
  uv run pytest -q
  ```

  23 tests, including the 20-request concurrency tests (one winner for
  different keys; 1×201 + 19×200 with one shared booking id for identical
  keys).

  ## Limitations

  - Fixed daily schedule (nine 1-hour slots, 09:00–18:00).
  - Only available slots are listed.
  - No frontend, authentication, payments, notifications, admin
    dashboard, or deployment infrastructure.

  ## Project Details

  - Actual time spent: 4.5 hours.

## AI Disclosure

This project was independently driven and developed by me, with AI tools
used as development assistants throughout the process.

My contributions included understanding the project requirements, planning
the implementation, making technical decisions, reviewing the code,
debugging issues, running and evaluating tests, validating API behaviour,
and refining the documentation.

AI assistance was used as follows:

- **ChatGPT:** Assisted with technical planning, architecture discussions,
  code explanations, debugging, and documentation.
- **OpenCode:** Assisted with code editing, test execution, and inspecting
  implementation and test results.

The final implementation was reviewed, exercised through manual API checks,
and evaluated using the automated test suite. No AI tool independently
certified or verified the project.

  ## Demonstration

  https://drive.google.com/file/d/1pggUznmWh2rkFCtjgaiZLM3gvUNohYmY/view?usp=drivesdk