# commit-and-push

Automate semantic git commit and push for this project.

## What This Command Does

1. **Stage all code changes** (except ignored, build, secret, and unrelated files).

2. **Ask you:** “What kind of changes did you make?”  
   Show you this list and prompt for your choice:
   - *feat*: New feature  
   - *fix*: Bug fix  
   - *docs*: Documentation changes  
   - *style*: Formatting, whitespace, missing semicolons, etc.  
   - *refactor*: Code change that neither fixes a bug nor adds a feature  
   - *perf*: Performance improvement  
   - *test*: Adding or fixing tests  
   - *chore*: Changes to the build process or auxiliary tools  
   - *ci*: Changes to CI configuration files and scripts

3. **Ask you:** “Please describe the changes in detail.”  
   (This becomes the body of your commit message.)

4. **Compose a semantic commit message** in the format:  
   \`<type>: <description>\`

5. **Commit** with your message.

6. **Push** to the default remote branch if changes are safe.

7. **If sensitive files (like .env) are detected**, warn and abort the commit/push.

---

## Example Interaction

**Claude:**  
What kind of changes did you make?  
(feat, fix, docs, style, refactor, perf, test, chore, ci)

**You:**  
feat

**Claude:**  
Please describe the changes in detail.

**You:**  
Added a dark mode toggle to the settings page

**Claude:**  
Committed:  
\`feat: Added a dark mode toggle to the settings page\`

(Then pushes if safe)