# Photoreactor

**[Project tracker](https://kelvinchow23.github.io/photo-reactor/)**: where the project stands, what is next and what needs a decision, with links to every record. It follows the work in progress on each branch.

<!-- This page is for someone who has never seen the project. The sections down to "Status" are
     the key ones: keep them, in this order and with these headings, and keep them current (the
     agent updates them at every gate; a person corrects them). Other sections may follow.
     Write objectively: say what the product is and does. Do not argue for it or describe
     minimalQMS here. No heading without content: each section below is written out when its
     gate fills it, and until then it stays in this comment. Time and cost of the development
     (the scorecard) are kept in 00_planning/scorecard.csv, not on this page. -->

<!-- Picture first: a render of the current design; at G3, a render of the released design.
     Add this line, outside the comment, when the first picture exists:
     ![Photoreactor](02_design/build_document/images/finished.png) -->

<!-- Then, with no heading: two or three plain sentences on what the product is and what it
     does, and one on what its results are good for and what they are not (e.g. relative
     measurements for monitoring; not calibrated). Written at G0, corrected at G3. -->
A photoreactor for self-driving labs: one controller (Raspberry Pi Zero 2 W) runs one to four
reactors, each a printed housing around a vial with a hub board (stirring, cooling fan, vial
temperature and light sensors) and up to two green LED modules. The light sensors give relative
readings for monitoring; they are not calibrated.

This repository is being brought under minimalQMS as revision A. **Nothing is approved or
released yet**: the design is a draft on its way to the first review (scope, requirements
and design together).

## Status

| | |
|---|---|
| Current stage | Scope (G0), not yet approved; design drafted ahead for one review of G0, G1 and G2 |
| Released revision | none yet |
| Units built | 0 under minimalQMS (one as-found unit exists: `02_design/as_found/`) |

<!-- SECTIONS TO ADD, in this order, each when its gate fills it. "## Status" stays after
     "## Specifications".

## Build
     From G2 (approved for build), updated at G3 (released): the revision and its date, then one
     row per document of the build package, each linking its file in 03_build_package/. After the
     release is tagged, also link the GitHub Release, which carries the same files.
     The "Human review" column says how far a person has checked each document, because an agent
     drafts them. Use these words, with what was done:
       Not reviewed by a person  - nobody has read it
       Read                      - a person read it through
       Reviewed in detail        - a person checked it line by line and their corrections are in
       Used                      - a person built, ordered or tested from it (say how many units)
     Write only what the person said or what the build records show. Never raise a level by
     inference: an approval of a review that lists a document is not a review of that document.
     A document meant for a person to follow (instructions, test procedure, user guide) that is
     "Not reviewed by a person" says so in bold, here and in the document itself.

| Document | File | Human review |
|---|---|---|
| Assembly instructions | | |
| A01 Bill of materials | | |
| A02 Make files | | |
| A03 Test procedure | | |
| A04 Build traveller | | |
| Operating and service guide | | |

## Tools and equipment
     From G2: every tool, machine and facility needed to make, build and test one unit (printer
     and material, hand tools with sizes, soldering, computer and software, network, test
     equipment). Take it from the assembly instructions and the test procedure. Someone who
     lacks one of these cannot build the product, so leave nothing out.

## Bill of materials (BOM)
     From G2, refreshed at G3: a short BOM, one row per part, with the cost per unit in CAD
     when every part is bought new, the price dates, and a total. A part whose price is not
     public says "on request" (SOP-005 section 6); a made part says "not priced" unless it was
     costed. Take the numbers from the OTS library's bom_cost.py, not by hand. Link A01.

| Part | Qty | Cost |
|---|---|---|
| **Total** | | |

## Specifications
     After G1, from 01_requirements/requirements.yaml: 4 to 8 lines. Name the main bought
     modules (sensors, controller) and link each to its manufacturer's page. At G3 add what
     the built units showed that a user must know (e.g. a reading that runs high).

## Design verification
     At G3: one row per requirement: ID, requirement, how it was verified, result (pass, fail or
     not verified, with a note). Written from the result fields in 01_requirements/requirements.yaml,
     the same source as the project tracker, so the two agree; where the tracker tool is present
     it writes this table. A requirement that was not verified is shown in bold, never left out.
     Say "validation" only if a validation activity was defined and run.
     Where the product has both hardware and software, give two tables: the item(s) in scope
     of this release first, with a count ("Hardware: in scope of this release. 10 of 10
     verified."), then the items that are not in scope, saying so in the heading. A requirement
     of an item that is not released is listed, never counted as verified and never left out.

## Status (rows to add at G3)
| Scope of the release | hardware, software, or both; and what is not released |
| Known limits | what was not tested, or not built as written |
| Project tracker | link to the published lifecycle tracker, when there is one |
     Then a photo of real units, from builds/B00n/.

## Lessons learned and future improvements
     From the first build on: one row per line of 02_design/future_improvements.csv (FI-nnn):
     what was observed and the suggested change. Link the file.

## Repository contents
     One row per folder, in the folders' numbered order (00_planning, 01_requirements, 02_design,
     03_build_package, 04_user_documents, builds, ...): what it holds, and a link to the same
     section of the project tracker, which follows the same order.

     End the section with a link to the tracker's "Key to the numbers" (lifecycle.html#key).

### Redlines
     After a build: a link to each marked-up document. A redline is delivered as a PDF of the
     document the build started from, with every correction marked in red (old text struck
     through, the new text beside or below it, numbered), next to the released document that
     includes them. The list of corrections (redlines.csv) is the source, not the deliverable.
-->

## As found

The design this project started from ("Photoreactor Rev B", an update to the
[AC-SDL4 photo-reactor](https://github.com/AC-SDL4/photo-reactor)) is kept as it was found:

- [As-found inventory and CAD](02_design/as_found/README.md)
- [As-found PCB designs, BOMs, Gerbers and STEP models](electrical/README.md)
- [MicroPython test programs](firmware/README.md)
- [Bench results](docs/bench-results.md)
- [Housing development](mechanical/housing/README.md)

---
Developed with [minimalQMS](https://github.com/kelvinchow23/minimal-qms-rulebook). Project code `PHR`.
