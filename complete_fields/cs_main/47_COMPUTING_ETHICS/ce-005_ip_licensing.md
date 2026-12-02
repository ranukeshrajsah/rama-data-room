---
id: ce-005
title: "Intellectual Property, Licensing, and Digital Rights"
domain: computing_ethics
subdomain: ip_licensing
abstract: "Intellectual property law governs the ownership and use of creative and innovative works in computing. This treatise covers copyright, patents, trademarks, trade secrets, open source licenses, software licensing models, digital rights management, and the tensions between IP protection and innovation, access, and free expression."
keywords: [intellectual property, copyright, patents, trademarks, trade secrets, open source licenses, software licensing, DRM, digital rights]
agent: agent_society_history
created: "2026-11-24"
updated: "2026-11-25"
version: "0.2"
sources: ["Lessig, 'Free Culture' (2004)", "Stallman, 'Free Software, Free Society' (2002)", "US Copyright Office", "WIPO IP treaties", "EU Copyright Directive"]
evidence_class: officially_specified
related: [ce-001, ce-006]
status: "DRAFT COMPLETE"
corpus_id: computer_science
corpus_path: complete_fields/cs_main/47_COMPUTING_ETHICS/ce-005_ip_licensing.md
document_type: document
last_reviewed: 2026-11-25
---

# Intellectual Property, Licensing, and Digital Rights

Intellectual property (IP) law governs the ownership and use of creative and innovative works. In computing, IP law covers software, algorithms, data, and digital content. This treatise covers the major IP doctrines, licensing models, and the tensions between protection and access.

## Copyright

### What is copyright?

Copyright protects original works of authorship: literary, artistic, musical, and dramatic works. In computing, copyright protects:

- **Source code**: the expression of software (not the ideas or algorithms).
- **Documentation**: manuals, comments, documentation.
- **Creative content**: images, audio, video, text.
- **Databases**: compilations of data (in some jurisdictions).

Copyright does not protect ideas, algorithms, or functional aspects—only the expression.

### Copyright duration

Copyright lasts for the life of the author plus 70 years (US, EU) or 50 years (some countries). For corporate works, 95 years from publication or 120 years from creation (US).

### Fair use and fair dealing

Copyright has exceptions:

- **Fair use** (US): allows limited use for criticism, commentary, education, research.
- **Fair dealing** (UK, Canada, Australia): similar exceptions with different scope.
- **Text and data mining**: EU allows TDM for research with opt-out.

### Software copyright

Software is protected as literary works. Copyright covers the source code expression but not the underlying ideas, algorithms, or functionality. This means:

- **Copying code**: requires permission or license.
- **Reimplementing functionality**: may be legal if not copying expression.
- **Clean-room design**: implementing from specification without access to source.

## Patents

### What is a patent?

Patents protect inventions: new and useful processes, machines, manufactures, or compositions of matter. In computing, patents cover:

- **Algorithms**: mathematical methods (in some jurisdictions).
- **Software processes**: business methods implemented in software.
- **Hardware**: processors, circuits, devices.

### Patentability challenges

- **Abstract ideas**: US Supreme Court (Alice v. CLS Bank, 2014) limited software patents.
- **Prior art**: must be novel and non-obvious.
- **Enablement**: must be sufficiently described.

### Patent pools and licensing

- **Patent pools**: groups of companies sharing patents (MPEG LA for video codecs).
- **FRAND licensing**: Fair, Reasonable, And Non-Discriminatory licensing for standard-essential patents.

## Trademarks

Trademarks protect names, logos, and brands:

- **Software names**: Windows, iOS, Android.
- **Company names**: Microsoft, Apple, Google.
- **Product names**: Photoshop, Office, Chrome.

Trademarks prevent confusion about source but do not protect functionality.

## Trade secrets

Trade secrets protect confidential business information:

- **Algorithms**: proprietary algorithms (Google's PageRank, recommendation algorithms).
- **Formulas**: Coca-Cola's recipe.
- **Processes**: manufacturing processes.

Trade secrets require reasonable efforts to maintain secrecy and can be protected indefinitely.

## Open source licenses

### Permissive licenses

- **MIT**: minimal restrictions.
- **Apache 2.0**: permissive with patent grant.
- **BSD**: permissive with attribution.

### Copyleft licenses

- **GPL**: strong copyleft, derivatives must be GPL.
- **LGPL**: weak copyleft.
- **AGPL**: network copyleft.
- **MPL**: file-level copyleft.

### License compatibility

Open source licenses have compatibility requirements:

- **GPL + permissive**: GPL requires derivatives to be GPL; permissive licenses allow proprietary use.
- **GPL + LGPL**: LGPL allows linking with GPL.
- **GPL + GPL**: compatible.

## Digital rights management (DRM)

DRM controls access to digital content:

- **Encryption**: encrypting content to prevent unauthorized access.
- **License keys**: requiring activation codes.
- **Watermarking**: embedding identifying information.
- **Region coding**: restricting content by geographic region.

### DRM controversies

- **User rights**: DRM can restrict legitimate uses (format shifting, backups).
- **Interoperability**: DRM can prevent interoperability.
- **Security**: DRM can introduce vulnerabilities.
- **DMCA**: Digital Millennium Copyright Act criminalizes circumventing DRM.

## The IP balance

### Protection vs. access

IP law balances incentives for innovation (protection) with access to knowledge (public domain). Too little protection reduces incentives; too much protection restricts access and innovation.

### Software patents controversy

Software patents are controversial:

- **Pro**: protect innovation, enable investment.
- **Con**: patent trolls, stifles innovation, abstract ideas.

### Open source vs. proprietary

Open source challenges the proprietary IP model:

- **Open source**: source code freely available, licenses enforce sharing.
- **Proprietary**: source code secret, licenses restrict use.

## Assessment

Intellectual property law is essential for incentivizing innovation but must balance protection with access. In computing, IP law covers software, algorithms, and digital content, with ongoing tensions between proprietary and open models. The future will require adapting IP law to new technologies (AI, blockchain) while preserving the balance between innovation and access.

## Formal definitions and doctrinal map

### The idea/expression dichotomy

The foundational limitation of copyright in software is the **idea–expression dichotomy** (17 U.S.C. § 102(b)): copyright protects the *expression* of an idea, never the idea itself. For software this yields a three-level hierarchy:

- **Ideas/algorithms/methods of operation**: unprotected (patents may cover some).
- **Expression**: source code, object code, UI text — protected by copyright.
- **Structure/sequences/organization**: a contested middle zone (the *Computer Associates v. Altai* "abstraction-filtration-comparison" test in the US).

Two programs can implement identical functionality with entirely different expression — clean-room reimplementation is the canonical legal strategy.

### Patent requirements

A patentable invention must satisfy four requirements: **patent-eligible subject matter** (Alice Corp. v. CLS Bank, 2014 excluded abstract ideas implemented on generic computers), **novelty** (35 U.S.C. § 102 prior art), **non-obviousness** (§ 103), and **enablement/written description** (§ 112). Software patents live or die at step one: "apply it on a computer" is not enough; there must be an inventive concept beyond the abstract idea.

### Trade secret requirements

Under the Defend Trade Secrets Act (DTSA, 2016) and UTSA, a trade secret requires (1) information deriving independent economic value from not being generally known, and (2) reasonable efforts to maintain secrecy. Unlike patents, protection is potentially perpetual but fragile — one disclosure destroys it. Reverse engineering is lawful.

## Worked example: license compatibility analysis

Suppose a company wants to combine code under MIT, GPL-3.0, and Apache-2.0 licenses in a distributed product:

- **MIT component**: permissive; compatible with anything; requires retaining copyright notice.
- **Apache-2.0 component**: permissive + explicit patent grant; compatible with GPL-3.0 (GPL-3.0 §13 permits combination with Apache-2.0). Requires NOTICE file retention.
- **GPL-3.0 component**: strong copyleft; the combined *distributed work* must be licensed GPL-3.0. Linking matters: mere aggregation on separate media is generally not a derivative work, but static/dynamic linking is legally contested and jurisdiction-dependent.

Conclusion: the distributed product must be GPL-3.0 (the most restrictive copyleft governs). The MIT and Apache code may be relicensed into GPL; the GPL code cannot be relicensed into proprietary. If the product is offered as a network service (SaaS), GPL-3.0 does *not* trigger copyleft on the server-side code — but **AGPL-3.0 does**; this is the key distinction for cloud software.

## Comparison table: IP instruments

| Instrument | Protects | Duration | Disclosure | Enforcement |
|---|---|---|---|---|
| Copyright | Expression (code, docs, content) | Life +70y (US/EU); 95y corporate | Automatic on fixation | Infringement suit; statutory damages |
| Patent | Inventions, processes, systems | ~20y from filing | Full public disclosure | Infringement suit; can be very costly |
| Trademark | Names, logos, brands | Indefinite (use-based) | Use in commerce | Likelihood-of-confusion suit |
| Trade secret | Confidential info (algorithms, formulas) | Indefinite while secret | Never disclosed | Misappropriation suit; DTSA/UTSA |
| Open license | Copyleft/share-alike terms | As licensed | Source must be shared | License breach = copyright infringement |

## Open source license taxonomy in practice

- **Permissive** (MIT, BSD, Apache-2.0): minimal obligations; Apache-2.0 adds patent retaliation clause — critical for corporate adoption.
- **Weak copyleft** (LGPL, MPL-2.0): copyleft applies to the licensed file/module only; permits proprietary linking.
- **Strong copyleft** (GPL-2.0/3.0): derivative works must be GPL; GPL-3.0 adds anti-tivoization and patent clauses.
- **Network copyleft** (AGPL): closes the SaaS loophole — network use triggers source disclosure.
- **Source-available** (BUSL, SSPL, Elastic License): *not* OSI-approved open source; source visible but use restricted (e.g., Redis/SSPL, HashiCorp/BUSL relicense events of 2024).

## Case studies

### Oracle v. Google (2021)

The Supreme Court held Google's copying of ~11,500 lines of Java API declarations to reimplement Android was **fair use** — a rare decisive ruling favoring interoperability. Significance: API reimplementation for compatibility received judicial blessing, though the ruling was explicitly narrow and did not resolve the general question of API copyrightability.

### SCO v. IBM / SCO v. Novell (2003–2014)

SCO claimed ownership of Unix/Linux IP and sued IBM, then effectively the entire Linux ecosystem. The litigation collapsed — SCO lost ownership claims and went bankrupt — but it demonstrated how uncertain software copyright ownership can chill an industry for a decade.

### The Redis/HashiCorp relicensing events (2024)

Redis Ltd. moved Redis from BSD to RSALv2/SSPL (source-available), and HashiCorp relicensed Terraform from MPL to BUSL after IBM's acquisition. These events ignited debate about whether "open source" as a business model is sustainable and accelerated forks (Valkey, OpenTofu). They are instructive counterexamples: license changes are legally permitted but can fracture communities and invite regulatory scrutiny (the EU's scrutiny of license changes as potential competition concerns is ongoing).

### The AI training data litigation wave (2023–present)

Authors, artists, and news organizations sued AI companies for training on copyrighted works without license. Cases raise unsettled questions: is training "fair use" (transformative)? Do models "memorize" expression? Is output infringement derivative of training data? Courts have begun ruling on narrower issues (e.g., summary judgments on some fair-use defenses in 2025) but the core questions remain legally unresolved — an open problem.

## Counterexamples and edge cases

- **Copyright doesn't protect functionality** — two independent clean-room implementations of a protocol can coexist legally (cf. clean-room BIOS implementations).
- **Patents can cover what copyright cannot**: an algorithm itself may be patentable even though its code's *expression* is what's copyrighted.
- **Trade secret vs. patent strategy**: Coca-Cola chose perpetual secrecy over 20-year patent disclosure; most pharma chose patents because secrecy couldn't protect a molecule once reverse-engineered.
- **"Open source" ≠ "public domain"**: open licenses still assert copyright; they grant conditional permissions. CC0/public-domain dedication is the only true relinquishment.

## Exercises

1. A startup wants to use a GPL-3.0 library in a proprietary SaaS product. Walk through why AGPL vs GPL matters here and what compliance options exist.
2. Apply the Alice two-step test to "a method for recommending products using collaborative filtering implemented on a server." Is it patent-eligible? Defend both answers.
3. In the Oracle v. Google case, what did the Court actually hold, and what did it explicitly decline to decide? Why does the distinction matter for API designers?
4. Compare the legal remedies available against (a) someone who copied your source code verbatim, (b) someone who patented your published algorithm, (c) someone who leaked your trade secret. Which protection is strongest in each scenario and why?
5. Analyze the Redis relicensing: was it legally permissible? What ecosystem responses followed? What does it reveal about the limits of license-based governance?

## Further reading

- Lessig, *Free Culture* (2004); Stallman, *Free Software, Free Society* (2002).
- Samuelson, "CONTU revisited" / "A world without intellectual property?" — foundational IP scholarship.
- Lemley, "Software patents and the return of Diaz v. Laboratories" / "The continuing piracy of software patents" — critical patent scholarship.
- Google LLC v. Oracle America, Inc., 593 U.S. ___ (2021).
- Alice Corp. v. CLS Bank International, 573 U.S. 208 (2014).
- Defend Trade Secrets Act, 18 U.S.C. § 1836; EU Directive 2016/943.
-OSI Open Source Definition; FSF's "How to choose a license"; choosealicense.com.
- Perens, "The art of writing free licenses" — historical license drafting.

## Synthesis (continued)

The IP landscape for software is best understood as a portfolio problem: copyright protects expression cheaply and automatically, patents protect functionality expensively and temporarily, trade secrets protect what must never be disclosed, and licenses mediate all of it contractually. The 2020s brought the field's deepest unsettled questions — AI training data, relicensing of successful open-source projects, and the global divergence between US and EU approaches — with no stable resolution in sight. Practitioners should treat license compliance and IP strategy as engineering concerns with legal consequences, not as afterthoughts.

## Additional doctrinal depth

### The merger and scenes à faire doctrines

Copyright's idea-expression dichotomy has two important refinements:

- **Merger doctrine**: when an idea can be expressed in only one or a few ways, the idea and expression "merge" — and copyright cannot protect the expression because it would monopolize the idea. Example: a simple accounting method implemented in the most straightforward code structure.
- **Scenes à faire**: standard techniques, methods, or stock elements that any author in the field would use (e.g., standard GUI elements, conventional programming patterns) are not copyrightable expression — they're the "scenes" any "play" in the genre must include.

These doctrines are why clean-room reimplementation works: the functional requirements of interoperability constrain the expression space so tightly that substantial similarity doesn't imply copying.

### Patent thickets and royalty stacking

In complex technologies (smartphones, wireless), hundreds of patents may cover a single product. Each patent holder can demand royalties; **royalty stacking** can make a product's IP costs exceed its price. Solutions:

- **Patent pools**: cross-licensing consortia (MPEG LA, Via Licensing, Open Invention Network for Linux).
- **FRAND commitments**: standard-essential patents must be licensed on Fair, Reasonable, And Non-Discriminatory terms — preventing hold-up (refusing to license until product ships, then demanding exorbitant fees).
- **Defensive publication**: publishing technical details to create prior art and prevent others from patenting — a defensive alternative to patenting.

### The open source business model problem

Open source creates a tension: the software is free, but the business must monetize something else (support, hosting, services, dual-licensing). The **dual-licensing model** (MySQL, Qt, MongoDB historically) offers the software under GPL for community and a commercial license for proprietary users — the copyright holder's exclusive right to relicense is what makes this work. When copyright ownership is fragmented (many contributors), dual-licensing becomes impossible unless a CLA (Contributor License Agreement) grants the project the right to relicense — the reason projects like the Linux kernel require CLAs while others (e.g., some Apache projects) don't.

### AI and copyright: the unsettled frontier

The 2023–2025 litigation wave raises questions with no settled answers:

- **Training as fair use?** Courts are weighing whether training on copyrighted works is "transformative" (learning patterns vs. reproducing expression). The *Authors Guild v. Google* precedent (Google Books fair use) suggests transformation analysis may favor AI companies, but the scale and commercial nature of LLM training distinguish it.
- **Output infringement**: can an LLM's output infringe copyright even if training was fair use? If the model memorizes and reproduces protected expression, output could be infringing — but proving memorization vs. independent generation is hard.
- **Copyrightability of AI-generated works**: the US Copyright Office's position (2023 guidance, affirmed in *Thaler v. Perlmutter* 2025) is that purely AI-generated works lack human authorship and are not copyrightable; human-authored selection/arrangement may be.
- **Licensing markets emerging**: stock photo agencies, news organizations, and authors' groups are licensing training data; some AI companies settled (e.g., AP–OpenAI, Axel Springer–OpenAI deals).

## More case studies

### The EU Copyright Directive (2019) Articles 15 and 17

The Directive's most controversial provisions:

- **Article 15** ("link tax"): gives publishers the right to remuneration when platforms display snippets of their content — leading to Spain's 2014 experiment where Google News withdrew from Spain entirely.
- **Article 17** ("upload filter"): requires platforms to prevent unauthorized copyrighted content from being uploaded — effectively mandating automated content recognition (YouTube's Content ID is the existing model). Critics call it a censorship machine; supporters call it necessary rights enforcement.

The implementation has been contentious: France's regulator fined Google for non-compliance; Germany's implementation was challenged; the practical effect on smaller platforms and remix culture remains debated.

### The Google Books fair use ruling (2015)

*Authors Guild v. Google* held that Google's mass digitization of books for search was fair use — the "transformative" purpose (enabling search, not substituting for reading) outweighed the copying. The ruling became the foundation for arguing that AI training on copyrighted works is similarly transformative — though AI companies' commercial exploitation of models trained on the data distinguishes their case.

### Oracle v. Google revisited (2021)

Beyond the fair-use holding: the Court declined to decide whether the Java API was copyrightable at all — a question left open. This ambiguity is typical of US software copyright law: courts resolve specific disputes narrowly rather than establishing general principles, leaving developers uncertain about what they can safely copy.

## Counterexamples: IP edge cases

- **Copyright doesn't protect algorithms** — but patents might. The same invention can be unprotectable by copyright (as an idea) yet protectable by patent (as a process).
- **Trade secrets can protect what patents disclose** — Coca-Cola's formula has been secret for 130+ years; if it were patented, competitors could legally replicate it after 20 years.
- **Open source licenses are enforceable contracts** — violating a GPL is copyright infringement, not just breach of contract; the copyright holder can sue for infringement damages.
- **"Public domain" software is rare** — most "free" software is actually copyrighted under permissive licenses; true public domain dedication requires explicit CC0 or similar.

## Exercises (continued)

6. A company contributes code to a GPL project under a CLA granting the project relicensing rights, then later wants to use that code in a proprietary product. Can it? What does the CLA permit, and what does copyright law say?
7. Apply the merger and scenes à faire doctrines to a hypothetical case: two companies independently implement the same USB device driver. When does similarity become infringement?
8. Analyze whether AI training on copyrighted books is more like Google Books (transformative search) or more like photocopying textbooks (non-transformative). What factors distinguish them?
9. Design a patent strategy for a startup with a novel recommendation algorithm: patent, trade secret, or defensive publication? Consider cost, disclosure risk, and enforcement difficulty.
10. The EU AI Act requires training-data transparency for high-risk AI. How does this interact with trade-secret protection for training data curation methods?

## Further reading (continued)

- Samuelson, "A world without intellectual property?" (1999) — philosophical foundation.
- Lessig, *Free Culture*; Boyle, *The Public Domain* (2008).
- Lemley & Burk, "Policy levers in patent law" (2003).
- EU Copyright Directive 2019/790; US Copyright Office AI guidance (2023, 2025).
- Samuelson, "Generative AI meets its copyright challenge" (2023).
- Open Invention Network; LOT Network (lot.dev) — patent non-aggression networks.
- FSF GPL FAQ; OSI license list; SPDX license identifiers.
- WIPO Lex — international IP treaties and case law.
