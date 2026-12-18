/* ==========================================================================
   EXPLAIN_IT: the Explain it step (kit module explain-it v1) for the guide.
   One entry per guide section that has one. Every answer comes from that
   section of guide.js (Lecture 13, MCMet-9_15_2026.pdf): its slides, and its
   (T) points from the lecture recording, marked (T) here too. Louis picked
   this step and Med Chem as its first course on 2026-12-18.
   ========================================================================== */
const EXPLAIN_IT = [
{
 "section": "gobj-2",
 "title": "CYP3A4",
 "where": "Lecture 13 (MCMet-9_15_2026.pdf), Objective 2 of 3, \"Identify key families/isoforms & impact on DM\", slides 30-31 (also slides 14-17, 20, 26 and 32-34)",
 "cards": [
  {
   "kind": "explain",
   "q": "Why is CYP3A4 the isoform that matters most for drugs?",
   "ans": "Because it handles the most drugs. CYP3A4 metabolises about one third of clinical drugs (slide 30; 30% on the slide 16 pie), which makes it the largest clinically relevant isoform (slide 30). So a drug you meet has a good chance of being a 3A4 substrate, and (T) every drug is profiled for 3A4 and 2D6 at a minimum.",
   "pts": [
    [
     "Metabolises about 1/3 of clinical drugs",
     "(slides 30, 16)"
    ],
    [
     "Largest clinically relevant isoform",
     "(slide 30)"
    ],
    [
     "(T) Every drug is profiled for 3A4 and 2D6",
     "(lecture)"
    ]
   ],
   "note": "Watch the wording: slide 30 also says 3A4 is 1/3 of liver CYP, but the slide 14 pie gives it 11%, with 2E1 the largest slice. A question showing that pie keys 2E1 as most expressed."
  },
  {
   "kind": "explain",
   "q": "Why does CYP3A4 matter so much for a drug taken by mouth?",
   "ans": "Because it sits where the drug is absorbed. 3A makes up 82% of the CYP in the small intestine (slide 15), and (T) the intestine is the absorption site. So 3A4 metabolises part of an oral dose before it reaches the systemic circulation. That metabolism before the circulation is the first-pass effect, and 3A4 is largely responsible for it (slide 30).",
   "pts": [
    [
     "3A is 82% of small-intestine CYP",
     "(slide 15)"
    ],
    [
     "(T) The intestine is the absorption site, so metabolism happens before the circulation",
     "(lecture)"
    ],
    [
     "Largely responsible for the first-pass effect",
     "(slide 30)"
    ]
   ]
  },
  {
   "kind": "explain",
   "q": "A patient on a CYP3A4 drug adds an inhibitor. What happens to the drug level, and why? How would an inducer differ?",
   "ans": "The level rises. An inhibitor blocks 3A4, so less of the drug is metabolised, and (T) the effect is fast because the inhibitor binds the enzyme directly. An inducer does the opposite: it raises the amount of enzyme, so the drug is metabolised faster, and (T) the effect is slow because new protein must be expressed. Slide 32 lists the common ones; (T) grapefruit juice and azole antifungals such as ketoconazole are inhibitors.",
   "pts": [
    [
     "Inhibitor: level rises, because less drug is metabolised",
     "(lecture)"
    ],
    [
     "Inhibition is fast (direct binding); induction is slow (new protein)",
     "(lecture)"
    ],
    [
     "Grapefruit juice and azole antifungals are inhibitors",
     "(slide 32)"
    ]
   ]
  },
  {
   "kind": "explain",
   "q": "For CYP3A4, what changes a drug level more: genes or other drugs? How is 2D6 different?",
   "ans": "Other drugs. Slide 30 lists only minor genetic factors for 3A4, and (T) its polymorphisms \"do not at present seem to be of high importance right now\". What it does list as big issues is induction and inhibition (slide 30). 2D6 is the contrast: it shows minimal induction, and people fall into four genetic phenotypes, UM, EM, IM and PM (slide 26).",
   "pts": [
    [
     "3A4: minor genetic factors",
     "(slide 30)"
    ],
    [
     "3A4: induction and inhibition are the big issues",
     "(slide 30)"
    ],
    [
     "2D6: minimal induction, four phenotypes UM, EM, IM, PM",
     "(slide 26)"
    ]
   ]
  },
  {
   "kind": "connect",
   "q": "Link these two facts: 3A is 82% of the CYP in the small intestine, and grapefruit juice inhibits 3A4. What does that mean for a 3A4 drug taken by mouth?",
   "ans": "The drug level goes up. Normally 3A4 in the intestine metabolises part of an oral dose before it reaches the circulation, because (T) the intestine is the absorption site (slides 15, 30). Grapefruit juice inhibits 3A4 (slide 32), so less of the dose is metabolised on the way in, and (T) an inhibitor makes substrate levels rise.",
   "pts": [
    [
     "Intestinal 3A4 normally metabolises part of an oral dose first",
     "(slides 15, 30)"
    ],
    [
     "Grapefruit juice inhibits 3A4",
     "(slide 32)"
    ],
    [
     "Less is metabolised, so the drug level rises",
     "(lecture)"
    ]
   ]
  },
  {
   "kind": "connect",
   "q": "Link these two facts: tobacco smoke contains PAHs, and CYP1A2 is inducible. Why does the professor ask a patient \"Do you smoke?\"",
   "ans": "Because smoking can speed up the metabolism of 1A2 drugs. PAHs (polycyclic aromatic hydrocarbons) from tobacco smoke are 1A2 inducers (slide 20), and tobacco is on the common inducer list (slide 32). (T) An inducer raises the amount of enzyme, so substrates are metabolised faster. (T) That is why the professor asks \"Do you smoke?\": smoke induces CYPs, which leads to drug interactions.",
   "pts": [
    [
     "PAHs in tobacco smoke induce 1A2",
     "(slides 20, 32)"
    ],
    [
     "Induction means more enzyme, so faster metabolism",
     "(lecture)"
    ],
    [
     "(T) Smoking status matters because of drug interactions",
     "(lecture)"
    ]
   ]
  },
  {
   "kind": "connect",
   "q": "Link these two facts: omeprazole is a CYP2C19 inhibitor, and R-warfarin is a 2C19 substrate. What happens when a patient takes both?",
   "ans": "Warfarin builds up, and the patient can bleed. Slide 17 puts R-warfarin under 2C19, and omeprazole heads the 2C19 inhibitor column (slide 34; also on the slide 32 inhibitor list). An inhibitor blocks the enzyme, so less R-warfarin is metabolised and its level rises (T). This is the slide basis for the professor's warfarin and omeprazole bleeding case.",
   "pts": [
    [
     "R-warfarin is a 2C19 substrate",
     "(slide 17)"
    ],
    [
     "Omeprazole inhibits 2C19",
     "(slides 32, 34)"
    ],
    [
     "Warfarin level rises, so bleeding risk",
     "(lecture)"
    ]
   ]
  }
 ]
}
];
