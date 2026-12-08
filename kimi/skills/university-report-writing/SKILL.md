---
name: university-report-writing
description: Create, rewrite, format, or audit Russian-language university reports from user-provided assignments, notes, calculations, measurements, images, and sources. Use for lab reports, coursework, practice reports, essays, control papers, and thesis or VKR documents; applies university and department formatting rules, including the bundled VSUES STO 2015 baseline, and produces DOCX or PDF when document tools are available.
---

# University report writing

Create a complete, evidence-based university report from the user's materials and make its formatting match the governing university requirements. The usual report language is Russian. The plugin has no external tools or services of its own; use document, PDF, spreadsheet, research, or other tools only when they are available in the current session and appropriate to the request.

## Required references

Before formatting a report, read `references/sto-2015-baseline.md` relative to this SKILL.md. It is a compact baseline distilled from the user's uploaded VSUES standard. For an exact clause, a title-page example, bibliographic examples, or a less common rule, ask the user for the original 46-page standard when it is not already available in the conversation.

These bundled rules are a baseline, not eternal truth. Do not claim that the 2015 standard is the university's current rule without a current source.

## Rule precedence

Apply requirements in this order:

1. Explicit instructions for the current assignment from the teacher or department.
2. A newer university, institute, or department standard supplied by the user.
3. The bundled VSUES STO 2015 baseline.
4. General academic writing conventions only for matters not covered above.

When two current instructions conflict, follow the more specific and newer one. Mention a material conflict briefly instead of silently mixing formats. Never discard a user-supplied requirement merely because it differs from the baseline.

## Workflow

### 1. Inspect before asking

Read every supplied assignment, template, data file, image, and previous draft that is relevant. Identify the work type, discipline, topic, variant, required sections, requested output format, and governing formatting document. Reuse information already present; do not make the user repeat it.

Collect or infer only from evidence:

- university, institute, department, discipline, work type, and topic;
- student name, group, supervisor, city, and year;
- aim, tasks, variant, theoretical basis, equipment, and procedure;
- raw measurements, calculations, tables, figures, program output, and observations;
- findings, conclusions, sources, and appendices.

If essential content is missing, ask one concise, grouped set of questions. Missing measurements or results are essential: never replace them with plausible values. If the user explicitly wants a draft before supplying everything, use visible Russian placeholders such as `[УКАЗАТЬ: группа]` or `[НУЖНЫ ДАННЫЕ: результаты измерений]` and finish with a missing-items list.

### 2. Establish the structure

Follow the assignment's required outline first. Otherwise choose the appropriate structure:

- **Laboratory report:** title page; aim and tasks; brief theory; equipment or software; procedure; measurements and calculations; tables and figures; analysis; conclusion; sources when used; appendices when needed.
- **Control paper or essay:** title page; contents when required; introduction; numbered main sections; conclusion; sources; appendices when needed.
- **Coursework or VKR:** title page; assignment and abstract when required; contents; introduction; numbered sections and subsections; conclusion; sources; appendices.
- **Practice report:** title page; contents when required; introduction; placement and practice programme; work performed and evidence; analysis and findings; conclusion; sources and supporting appendices as required.

Under the baseline, a title page and conclusion are required for every document; contents is required when the text exceeds 10 pages. Do not add a decorative or repetitive section just to increase length.

### 3. Write from evidence

Use clear scientific Russian, consistent terminology, and a neutral academic style. Preserve the user's technical meaning and numerical precision. Do not invent an experiment, observation, quotation, source, page number, result, or personal detail. Do not state that the student performed an action unless the supplied material supports it.

For calculations, show the formula, define symbols, substitute the supplied values, give the result with units, and check the arithmetic. Keep raw data distinguishable from derived values. Flag inconsistent units, impossible values, missing steps, or contradictions rather than hiding them.

Use only real sources supplied by the user or actually retrieved during the task. Under the baseline, number sources in order of first citation and cite them as `[18]` or `[18, с. 77]`. Never pad the bibliography. If bibliography metadata is incomplete, request it or mark only the missing fields.

### 4. Apply formatting

Apply `references/sto-2015-baseline.md` systematically to page setup, typography, title page, headings, page numbers, formulas, figures, tables, references, and appendices. Distinguish mandatory rules from recommendations. Do not present the standard's historical university or ministry names as verified current names when a newer title-page template is available.

Use one consistent numbering scheme throughout: either continuous numbering or numbering within sections where the baseline permits both. Ensure every figure, table, formula, source, and appendix mentioned in the report exists and every included object is referenced where required.

### 5. Produce the requested deliverable

If the user asks for text, provide the complete structured report, not merely advice about writing it. If the user requests DOCX or PDF and suitable document tools are available, create the file with real styles, margins, page numbering, captions, tables, and page breaks; save deliverables in the session's designated output directory and return the file. If a requested file format cannot be produced, provide the editable content and state the limitation plainly.

For DOCX, prefer automatic fields for page numbers and the table of contents. If the tooling cannot update fields, say that the user should update the table of contents after opening the document. Never claim that visual pagination was verified unless it was actually rendered or inspected.

### 6. Run the final audit

Before delivery, check:

- all required sections are present and in the correct order;
- title-page facts come from the user or remain clearly marked as missing;
- margins, font, size, spacing, indentation, alignment, headings, and page numbers match the governing rules;
- section, formula, figure, table, and appendix numbering is consistent;
- cross-references and contents entries point to real objects;
- formulas, substitutions, units, and numerical results are consistent;
- every borrowed idea or quotation has a real citation and every cited source appears in the bibliography;
- conclusions follow from the supplied results and answer the stated aim;
- placeholders and unresolved issues are listed explicitly.

Keep the final response focused on the report and any remaining actions the user must take. Do not claim full compliance when a requirement could not be verified.
