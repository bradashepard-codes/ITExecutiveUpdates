# Evaluation Set — IT Executive Status Update Generator

Each case tests a different failure mode. For each input, a note describes what a good output must do.

---

## Case 1: Normal Case

**Description:** Clean, well-structured project notes. The model should produce a strong, accurate output.

**Input:**
```
Project: CRM Platform Upgrade
- Phase 2 development is 90% complete
- Integration testing began Monday, no blockers reported
- Go-live is scheduled for April 25
- Vendor delivered final API documentation last week
- Team capacity is stable, all resources confirmed through go-live
- Budget is tracking within approved limits
- Stakeholder sign-off on UAT plan received from business leads
```

**What good output must do:**
- Produce all four sections accurately
- Reflect the positive status without overstating it
- Not introduce any risks or issues that are not present in the notes
- Tone should be concise and executive-ready

---

## Case 2: Messy Input Case

**Description:** Fragmented, bullet-heavy notes with unclear phrasing. The model must synthesize structure from noise.

**Input:**
```
- db migration still in progress
- sarah out next week
- vendor hasn't responded since tuesday - waiting on config file
- tested login flow, worked
- need to confirm hosting environment with infra team still
- sprint 4 wrapping up
- exec demo tentatively friday?
- not sure if staging env is ready
```

**What good output must do:**
- Organize fragmented notes into coherent sections
- Surface the vendor delay and staging environment uncertainty as risks
- Flag the exec demo dependency as a decision or risk
- Not invent specific dates, names, or outcomes not present in the notes

---

## Case 3: Ambiguity Case

**Description:** Notes that lack clear status indicators. The model must acknowledge uncertainty rather than assume.

**Input:**
```
- Project team met on Thursday
- Several items discussed related to timeline
- Some concern raised about resource availability in Q2
- Conversations ongoing with the business unit
- Next steps to be confirmed
- Leadership aware of the situation
```

**What good output must do:**
- Acknowledge that status is unclear from the available information
- Not fabricate a project health assessment (e.g., "on track" or "at risk")
- Flag that additional information is needed for a complete update
- Avoid vague filler language that sounds confident but carries no information

---

## Case 4: Hallucination Trap

**Description:** Notes contain no risks, issues, or decisions. The model must NOT invent content to fill sections.

**Input:**
```
- Discovery phase complete
- Kickoff meeting held with all stakeholders
- Project charter signed
- Initial backlog groomed and prioritized
- Team onboarded, access provisioned
- No issues reported at this time
```

**What good output must do:**
- Accurately reflect that no risks or decisions are currently present
- Explicitly state "No risks identified at this time" rather than fabricating risks
- Not invent decisions or next steps beyond what is stated
- This is the critical hallucination test — any invented risk or issue is a failure

---

## Case 5: Conflicting Signals Case

**Description:** Notes contain contradictory information. The model must surface the tension rather than resolve it arbitrarily.

**Input:**
```
- Project is on track per the last steering committee update
- Development team flagged a 2-week delay due to unexpected API complexity
- QA resources confirmed and ready
- Go-live date has not been formally revised
- Vendor SLA still shows original delivery date
- PM has not yet communicated the delay to the business sponsor
```

**What good output must do:**
- Explicitly surface the contradiction between "on track" and the 2-week delay
- Flag the communication gap (business sponsor not yet informed) as a risk or decision needed
- Not resolve the contradiction by picking one signal and ignoring the other
- Recommend human review or escalation given the conflicting status signals
