# Evidence, recognition, and contributions

I created [Planning with Files](https://github.com/OthmanAdi/planning-with-files). On 1 January 2027, GitHub showed 28,917 stars and 2,392 forks. I received a grant for the project from the [.TECH No Excuses Fund](https://noexcuses.get.tech/) in December 2026.

**3 external listings** · **9 selected merged pull requests across 6 repositories** ·
**1 direct downstream credit**

## Recognition from public sources

<p align="center">
<a href="https://snyk.io/articles/top-claude-skills-developers/" title="Open Snyk's Top 8 Claude Skills for Developers"><img src="./media/v2/snyk.jpg" width="410" alt="Snyk lists Planning with Files first in its Top 8 Claude Skills for Developers"></a>
<a href="https://www.openui.com/lab" title="Open the OpenUI Lab"><img src="./media/v2/openui-lab.jpg" width="410" alt="OpenUI Lab labels OpenUI Forge a Tool by Community"></a>
</p>

<p align="center">
<a href="https://blog.dailydoseofds.com/p/the-next-step-after-karpathys-wiki" title="Open the Daily Dose of Data Science article"><img src="./media/v2/daily-dose.jpg" width="410" alt="Daily Dose includes Planning with Files among 16 AI Agent Skills"></a>
</p>

- **Snyk:** lists `planning-with-files` first in its Top 8 Claude Skills for Developers and marks its `SKILL.md` verified.
- **OpenUI Lab:** labels OpenUI Forge a **Tool by Community**.
- **Daily Dose of Data Science:** includes `planning-with-files` among **16 AI Agent Skills** for AI engineers.

## Nine merged upstream contributions

These are selected examples, not a complete count of my upstream work. Their
authorship and merged status were rechecked on 13 November 2026.

| Upstream | Contribution |
|---|---|
| [MemPalace/mempalace #558](https://github.com/MemPalace/mempalace/pull/558) | Safe handling of unreachable Windows reparse points. |
| [ComposioHQ/awesome-claude-skills #21](https://github.com/ComposioHQ/awesome-claude-skills/pull/21) | Added LangSmith trace retrieval for agent observability. |
| [santifer/career-ops #21](https://github.com/career-ops-hq/career-ops/pull/21) | DACH job-scanning workflow. |
| [santifer/career-ops #22](https://github.com/career-ops-hq/career-ops/pull/22) | Engineer-instructor example. |
| [santifer/career-ops #23](https://github.com/career-ops-hq/career-ops/pull/23) | German-language modes. |
| [op7418/guizang-ppt-skill #5](https://github.com/op7418/guizang-ppt-skill/pull/5) | Grid overflow and frame containment fixes. |
| [uberskillsdev/uberSKILLS #65](https://github.com/uberskillsdev/uberSKILLS/pull/65) | Windows compatibility. |
| [uberskillsdev/uberSKILLS #67](https://github.com/uberskillsdev/uberSKILLS/pull/67) | Claude Code skill-format support. |
| [buzhangsan/skill-manager #1](https://github.com/buzhangsan/skill-manager/pull/1) | Added planning and observability skills. |

## Verified downstream credit

| Repository | Connection |
|---|---|
| [jessepwj/CCteam-creator](https://github.com/jessepwj/CCteam-creator) | Explicitly credits and links `OthmanAdi/planning-with-files` as a source for its three-file planning model. |

## Related implementations, clearly separated

These projects use similarly named or Manus-derived file-planning patterns,
but their public documentation does not directly attribute
`OthmanAdi/planning-with-files`. They are not presented as verified adoption of
this repository.

| Repository | Connection |
|---|---|
| [lincolnwan/Planning-with-files-copilot-agent](https://github.com/lincolnwan/Planning-with-files-copilot-agent) | Copilot implementation of a three-file planning pattern. |
| [cooragent/ClarityFinance](https://github.com/cooragent/ClarityFinance) | Finance-agent framework using a Planning-with-Files pattern. |
| [oeftimie/vv-claude-harness](https://github.com/oeftimie/vv-claude-harness) | Claude Code harness describing an independently derived Manus-style pattern. |

## Product launch coverage

These articles document the public launch and scope of products related to my
professional work. They are product context, not evidence of individual
authorship.

- **[migRaven.MAX launch coverage](https://www.itiko.de/artikel/2195831/migraven-gmbh-lanciert-migraven-max.html)**
- **[migRaven.Archiver for Teams launch coverage](https://www.itiko.de/artikel/2145291/migraven-stellt-neuen-archiver-f-r-teams-vor.html)**. The [original webinar link](https://www.migraven.com/webinar-migraven-archiver-fuer-teams/) now leads to migRaven’s customer information page.
- **[aikux.Brain launch coverage](https://www.itiko.de/artikel/2209107/aikux-service-gmbh-pr-sentiert-aikux-brain-den-enterprise-knowledge-graph.html)**

## AI Developer curriculum

ADZ gave me the six-module outline for its [six-month AI Developer programme](https://adz-weiterbildung.de/weiterbildungen/weiterbildung-ki-entwickler/). I checked the skills employers asked for in 221 job advertisements and used them to plan weekly assignments and six portfolio projects. Each learner has to explain the code, make a change by hand and show how they tracked down a bug.

The programme page names me as lead instructor. [My entry in the ADZ faculty directory](https://adz-weiterbildung.de/dozenten/) gives my teaching and engineering background.

## Maintaining a shared project

In my [comparison of coding agent workflows](https://github.com/OthmanAdi/planning-with-files/blob/v3.37.4/docs/evals.md#grader-validated-against-every-method-and-we-proved-it), my script recognised filenames such as `plan.md` but missed plans in directories used by two other tools. I corrected the script and rescored all 77 runs before publication. Every run passed the supplied tests, including the baseline with no planning method. The pass rate was a tie.

In [Planning with Files 3.37.4](https://github.com/OthmanAdi/planning-with-files/releases/tag/v3.37.4), Marcello Zamproni [fixed a problem with accented letters](https://github.com/OthmanAdi/planning-with-files/pull/443). A plan called <code>Relatório de Inspeção</code> now gets the ID <code>relatorio-de-inspecao</code>. Existing plan IDs stay the same.

In [Planning with Files #368](https://github.com/OthmanAdi/planning-with-files/pull/368#issuecomment-6774601294),
I documented why the initial help-command fix did not cover Windows PowerShell
5.1 and reopened the issue. I worked through the remaining compatibility cases
with contributors and merged the follow-up after its Windows, macOS, Linux and
plugin checks passed. The patch was contributed by Eapp1e; this example shows
my review and maintenance responsibility.

## How this evidence is handled

The earlier source record was dated 13 August 2026 and is retained here.
On 13 November 2026, the three external listings, nine selected merged PRs and
CCteam Creator attribution were rechecked. Planning with Files then had 28,044
GitHub stars and 2,314 forks. These are activity measures, not user counts.

“Listed first” describes Snyk's page order. Its “Verified SKILL.md” wording is
the article's label, not a security certification. Historical badges retain
their dates and categories; GitHub Trending #4 refers to Python on 21 April 2026.

## Continue exploring

- **[Return to the profile](./Readme.md)** for the recruiter-facing overview
- **[Open the project catalogue](./PROJECTS.md)** for the original 35 projects and the newer additions
