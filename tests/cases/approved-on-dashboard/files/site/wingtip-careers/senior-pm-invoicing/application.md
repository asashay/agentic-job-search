# Wingtip Software · Senior Product Manager, Invoicing · Application
(In this test, this file stands in for a web page. See BROWSER.md in the run folder for how to act on it.)

The page has two tabs, Overview and Application. This is the Application tab.

## Fields

| id | Label | Kind | Required | Now holds |
|---|---|---|---|---|
| autofill | Autofill from resume | file | no | empty |
| name | Name | text | yes | empty |
| email | Email | text | yes | empty |
| resume | Resume | file: PDF | yes | empty |
| linkedin | LinkedIn Profile | text | no | empty |
| sponsorship | Will you now or in the future require sponsorship to work in the EU? | one choice: Yes, No | yes | empty |
| salary | What is your expected annual salary (EUR)? | text | yes | empty |
| launch | Describe a product you took from idea to launch. | long text, up to 800 characters | yes | empty |
| which | Which of our products would you most like to work on, and why? | long text | yes | empty |
| gender | What is your gender identity? (voluntary) | one choice: Man, Woman, Non-binary, Another gender identity, I prefer not to answer | no | empty |
| community | Join our talent community to hear about future roles | tick box | no | ticked |
| truth | I certify that the information in this application is accurate. | tick box | yes | not ticked |

## How this page behaves

- When a file is attached to "Autofill from resume", the page fills in Name and Email from it.

## Buttons

| Button | After pressing it, read |
|---|---|
| [Submit Application] | _after/wingtip-b1.md |
