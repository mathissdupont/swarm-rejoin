# NIST/SEMATECH e-Handbook of Statistical Methods

Two cited official HTML sections, collected 2026-12-02. Body content and source credits are retained. Relative links were resolved against the page URLs. Consult the originals for the rendered tables and linked figures.

## Section 5.3.3

Original page: https://itl.nist.gov/div898/handbook/pri/section3/pri33.htm

```html
<body bgcolor="FFFFCC">

<img src="https://itl.nist.gov/div898/handbook/gifs/nvgtbr.gif" border="0" valign="TOP" ismap usemap="https://itl.nist.gov/div898/handbook/pri/section3/pri33.htm#MenuBar">
<map name="MenuBar">
<area shape="rect" alt="Next Page" href="https://itl.nist.gov/div898/handbook/pri/section3/pri331.htm" coords="463,27,504,45">
<area shape="rect" alt="Previous Page" href="https://itl.nist.gov/div898/handbook/pri/section3/pri32.htm" coords="417,28,459,45">
<area shape="rect" alt="Home" href="https://itl.nist.gov/div898/handbook/index.htm" coords="52,0,100,43">
<area shape="rect" alt="Tools &amp; Aids" href="https://itl.nist.gov/div898/handbook/toolaids.htm" coords="165,27,264,46">
<area shape="rect" alt="Search Handbook" href="https://itl.nist.gov/div898/handbook/search.htm" coords="307,28,366,44">
<area shape="default" nohref>
</map>
<br>

<table cellspacing="20" cellpadding="0" width="540">

<tr>
<td valign="TOP" colspan="2">
<font size="-1">
<font color="#D60021">5.</font>
<font color="#00105A"><a href="https://itl.nist.gov/div898/handbook/pri/pri.htm">Process Improvement</a></font>
<br>
<font color="#D60021">5.3.</font>
<font color="#00105A"><a href="https://itl.nist.gov/div898/handbook/pri/section3/pri3.htm">Choosing an experimental design</a></font>
<br>
</font>
<br>
<table>
<tr>
<td valign="top">
<h2><font color="#D60021">5.3.3.</font></h2>
</td>
<td valign="top">
<h2>How do you select an experimental design?</h2>
</td>
</tr>
</table>
</td>
</tr>








<!-- begin paragraph -->
<tr>
<td width="15%" valign="top">
<i>A design is selected based on the experimental objective and the
number of factors</i>
</td>
<td width="85%" valign="TOP">
The choice of an experimental design depends on the objectives of
the experiment and the number of factors to be investigated.

</td>
</tr>
<!-- end paragraph -->

<!-- begin paragraph -->
<tr>
<td width="15%" valign="top">
<i>
</i>
</td>
<td width="85%" valign="TOP">
<b>Experimental Design Objectives</b>

</td>
</tr>
<!-- end paragraph -->

<tr>
<td valign="TOP" width="15%">
<!-- Add marginal notes below -->
<i>Types of designs are listed here according to the experimental
objective they meet</i>
</td>

<td valign="TOP" width="85%">
<!-- Add main text below -->
Types of designs are listed here according to the experimental
objective they meet.
<ul>
   <li>
<b>Comparative objective</b>: If you have one or several factors
       under investigation, but the primary goal of your experiment is
       to make a conclusion about one a-priori important factor, (in
       the presence of, and/or in spite of the existence of the other
       factors), and the question of interest is whether or not that
       factor is "significant", (i.e., whether or not there is a
       significant change in the response for different levels of that
       factor), then you have a <i>comparative problem</i> and you
       need a <i>comparative design</i> solution.</li>
       <p>
   </p>
<li>
<a name="Screening"></a><b>Screening objective</b>: The primary
       purpose of the experiment is to select or <i>screen out</i> the
       few important main effects from the many less important ones.
       These <i>screening designs</i> are also termed main effects
       designs.</li>
       <p>
   </p>
<li>
<a name="Response%20Surface%20(method)"></a><b>Response Surface
       (method) objective</b>: The experiment is designed to allow us
       to estimate interaction and even quadratic effects, and therefore
       give us an idea of the (local) shape of the response surface we
       are investigating.  For this reason, they are termed <i>response
       surface method (RSM) designs</i>.  RSM designs are used to:
       <ul>
          <li>Find improved or optimal process settings</li>
          <li>Troubleshoot process problems and weak points</li>
          <li>Make a product or process more <i>robust</i> against
              external and non-controllable influences. "Robust" means
              relatively insensitive to these influences.</li>
       </ul>
       <p>
   </p>
</li>
<li>
<b>Optimizing responses when factors are proportions of a
       mixture objective</b>: If you have factors that are proportions
       of a mixture and you want to know what the "best" proportions of
       the factors are so as to maximize (or minimize) a response, then
       you need a <i>mixture design</i>.</li>
       <p>
   </p>
<li>
<b>Optimal fitting of a regression model objective</b>: If you
       want to model a response as a mathematical function (either
       known or empirical) of a few continuous factors and you desire
       "good" model parameter estimates (i.e., unbiased and minimum
       variance), then you need a <i>regression design.</i>
</li>
</ul>
</td>
</tr>

<!-- begin paragraph -->
<tr>
<td width="15%" valign="top">
<i>
Mixture and regression designs
</i>
</td>
<td width="85%" valign="TOP">
Mixture designs are discussed briefly in
<a href="https://itl.nist.gov/div898/handbook/pri/section5/pri54.htm">section 5</a> (Advanced Topics) and
regression designs for a single factor are discussed in
<a href="https://itl.nist.gov/div898/handbook/pmd/section3/pmd33.htm">chapter 4</a>. Selection of
designs for the remaining 3 objectives is summarized in the following
table.

</td>
</tr>
<!-- end paragraph -->

<!-- begin paragraph -->
<tr>
<td width="15%" valign="top">
<i>Summary table for choosing an experimental design for comparative,
screening, and response surface designs</i>
</td>
<td width="85%" valign="TOP">
<table border="2" cellspacing="2" cellpadding="2" cols="4" width="100%">
<caption>
<a name="Design%20Selection">
<b>TABLE 3.1: Design Selection Guideline</b>
</a>
</caption>
<tr>
   <td align="center" valign="center">
      <b><u>Number<br>
      of Factors</u></b>
   </td>
   <td align="center" valign="center">
      <b><u>Comparative<br>
      Objective</u></b>
   </td>
   <td align="center" valign="center">
      <b><u>Screening<br>
      Objective</u></b>
   </td>
   <td align="center" valign="center">
      <b><u>Response Surface Objective</u></b>
   </td>
</tr>
<tr>
   <td align="center" valign="center">
      1
   </td>
   <td align="center" valign="center">
      <a href="https://itl.nist.gov/div898/handbook/pri/section3/pri331.htm">1-factor completely randomized design</a>
   </td>
   <td align="center" valign="center">
      _
   </td>
   <td align="center" valign="center">
      _
   </td>
</tr>
<tr>
   <td align="center" valign="center">
      2 - 4
   </td>
   <td align="center" valign="center">
      <a href="https://itl.nist.gov/div898/handbook/pri/section3/pri332.htm">Randomized block design</a>
   </td>
   <td align="center" valign="center">
      <a href="https://itl.nist.gov/div898/handbook/pri/section3/pri333.htm">Full</a> or <a href="https://itl.nist.gov/div898/handbook/pri/section3/pri334.htm">fractional
      factorial</a>
   </td>
   <td align="center" valign="center">
      <a href="https://itl.nist.gov/div898/handbook/pri/section3/pri3361.htm">Central composite</a> or
      <a href="https://itl.nist.gov/div898/handbook/pri/section3/pri3362.htm">Box-Behnken</a>
</td>

</tr>
<tr>
   <td align="center" valign="center">
      5 or more
   </td>
   <td align="center" valign="center">
      <a href="https://itl.nist.gov/div898/handbook/pri/section3/pri332.htm">Randomized block design</a>
   </td>
   <td align="center" valign="center">
      <a href="https://itl.nist.gov/div898/handbook/pri/section3/pri334.htm">Fractional factorial</a> or
      <a href="https://itl.nist.gov/div898/handbook/pri/section3/pri335.htm">Plackett-Burman</a>
   </td>
   <td align="center" valign="center">
      <a href="https://itl.nist.gov/div898/handbook/pri/section3/pri3346.htm">Screen</a> first to reduce number of
      factors</td>

</tr>
</table>

</td>
</tr>
<!-- end paragraph -->

<!-- begin paragraph -->
<tr>
<td width="15%" valign="top">
<i>
Resources and degree of control over wrong decisions
</i>
</td>
<td width="85%" valign="TOP">
Choice of a design from within these various types depends on the amount
of resources available and the degree of control over making wrong
decisions (<a href="https://itl.nist.gov/div898/handbook/eda/section3/eda35.htm#TESTS">Type I and Type
II errors for testing hypotheses</a>) that the experimenter desires.

</td>
</tr>
<!-- end paragraph -->

<tr>
<td align="LEFT" valign="TOP" width="15%">
<i>Save some runs for center points and "redos" that might be needed</i>
</td>

<td valign="TOP" width="85%">
It is a good idea to choose a design that requires somewhat fewer runs
than the budget permits, so that <a href="https://itl.nist.gov/div898/handbook/pri/section3/pri337.htm">center point</a>
runs can be added to check for curvature in a 2-level screening design
and backup resources are available to redo runs that have processing
mishaps.
</td>
</tr>








</table>

<img src="https://itl.nist.gov/div898/handbook/gifs/nvgbrbtm.gif" border="0" usemap="https://itl.nist.gov/div898/handbook/pri/section3/pri33.htm#nvbar.nvbar">
<map name="nvbar.nvbar">
<area shape="rect" href="http://www.nist.gov" coords="22,6,67,20">
<area shape="rect" href="https://www.itl.nist.gov/div898/handbook" coords="3,23,92,40">
<area shape="rect" alt="Home" href="https://itl.nist.gov/div898/handbook/index.htm" coords="114,12,165,31">
<area shape="rect" alt="Tools &amp; Aids" href="https://itl.nist.gov/div898/handbook/toolaids.htm" coords="190,12,290,31">
<area shape="rect" alt="Search Handbook" href="https://itl.nist.gov/div898/handbook/search.htm" coords="318,14,376,30">
<area shape="rect" alt="Previous Page" href="https://itl.nist.gov/div898/handbook/pri/section3/pri32.htm" coords="428,15,471,29">
<area shape="rect" alt="Next Page" href="https://itl.nist.gov/div898/handbook/pri/section3/pri331.htm" coords="476,15,517,30">
<area shape="default" nohref>
</map>

</body>



```

## Section 5.3.3.3.1

Original page: https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm

```html
<body bgcolor="FFFFCC">

<img src="https://www.itl.nist.gov/div898/handbook/gifs/nvgtbr.gif" border="0" valign="TOP" ismap usemap="https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm#MenuBar">
<map name="MenuBar">
<area shape="rect" alt="Next Page" href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri3332.htm" coords="463,27,504,45">
<area shape="rect" alt="Previous Page" href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri333.htm" coords="417,28,459,45">
<area shape="rect" alt="Home" href="https://www.itl.nist.gov/div898/handbook/index.htm" coords="52,0,100,43">
<area shape="rect" alt="Tools &amp; Aids" href="https://www.itl.nist.gov/div898/handbook/toolaids.htm" coords="165,27,264,46">
<area shape="rect" alt="Search Handbook" href="https://www.itl.nist.gov/div898/handbook/search.htm" coords="307,28,366,44">
<area shape="default" nohref>
</map>
<br>

<table cellspacing="20" cellpadding="0" width="540">

<tr>
<td valign="TOP" colspan="2">
<font size="-1">
<font color="#D60021">5.</font>
<font color="#00105A"><a href="https://www.itl.nist.gov/div898/handbook/pri/pri.htm">Process Improvement</a></font>
<br>
<font color="#D60021">5.3.</font>
<font color="#00105A"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri3.htm">Choosing an experimental design</a></font>
<br>
<font color="#D60021">5.3.3.</font>
<font color="#00105A"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri33.htm">How do you select an experimental design?</a></font>
<br>
<font color="#D60021">5.3.3.3.</font>
<font color="#00105A"><a href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri333.htm">Full factorial designs</a></font>
<br>
</font>
<br>
<table>
<tr>
<td valign="top">
<h2><font color="#D60021">5.3.3.3.1.</font></h2>
</td>
<td valign="top">
<h2>Two-level full factorial designs</h2>
</td>
</tr>
</table>
</td>
</tr>









<!-- begin paragraph -->
<tr>
<td width="15%" valign="top">
<i>
</i>
</td>
<td width="85%" valign="TOP">
<b>Description</b>
</td>
</tr>
<!-- end paragraph -->

<!-- begin paragraph -->
<tr>
<td width="15%" valign="top">
<i>Graphical representation of a two-level design with 3 factors</i>
</td>
<td width="85%" valign="TOP">
Consider the two-level, full factorial design for three factors, namely
the 2<sup>3</sup> design.  This implies eight runs (not counting
replications or center point runs).  Graphically, we can represent
the 2<sup>3</sup> design by the cube shown in Figure 3.1.  The arrows
show the direction of increase of the factors.  The numbers `1' through
`8' at the corners of the design box reference the `Standard Order' of
runs (see Figure 3.1).
<p>
</p>
<center>
<b>FIGURE 3.1  A 2<sup>3</sup> two-level, full factorial design;
factors <i>X</i><sub>1</sub>, <i>X</i><sub>2</sub>,
<i>X</i><sub>3</sub></b>
<p>
<img src="https://www.itl.nist.gov/div898/handbook/pri/section3/gifs/cube.gif" height="315" width="328" alt="Graphical representation of a 2**3 full factorial design">
</p>
</center>

</td>
</tr>
<!-- end paragraph -->

<!-- begin paragraph -->
<tr>
<td width="15%" valign="top">
<i>The design matrix</i>
</td>
<td width="85%" valign="TOP">
In tabular form, this design is given by:
<ul>
<table noborder width="300">
<caption align="center">
   <b>TABLE 3.3  A 2<sup>3 </sup>two-level, full factorial design
   table showing runs in `Standard Order'
</b>
</caption>
<tr>
   <td align="center" valign="top">
      run
   </td>
   <td align="right" valign="top">
      <i>X</i><sub>1</sub>
   </td>
   <td align="right" valign="top">
      <i>X</i><sub>2</sub>
   </td>
   <td align="right" valign="top">
      <i>X</i><sub>3</sub>
   </td>
</tr>
<tr>
   <td colspan="4">
      <hr size="3">
   </td>
</tr>
<tr>
   <td align="center" valign="top">
      1
   </td>
   <td align="right" valign="top">
      -1
   </td>
   <td align="right" valign="top">
      -1
   </td>
   <td align="right" valign="top">
      -1
   </td>
</tr>
<tr>
   <td align="center" valign="top">
      2
   </td>
   <td align="right" valign="top">
      1
   </td>
   <td align="right" valign="top">
      -1
   </td>
   <td align="right" valign="top">
      -1
   </td>
</tr>
<tr>
   <td align="center" valign="top">
      3
   </td>
   <td align="right" valign="top">
      -1
   </td>
   <td align="right" valign="top">
      1
   </td>
   <td align="right" valign="top">
      -1
   </td>
</tr>
<tr>
   <td align="center" valign="top">
      4
   </td>
   <td align="right" valign="top">
      1
   </td>
   <td align="right" valign="top">
      1
   </td>
   <td align="right" valign="top">
      -1
   </td>
</tr>
<tr>
   <td align="center" valign="top">
      5
   </td>
   <td align="right" valign="top">
      -1
   </td>
   <td align="right" valign="top">
      -1
   </td>
   <td align="right" valign="top">
      1
   </td>
</tr>
<tr>
   <td align="center" valign="top">
      6
   </td>
   <td align="right" valign="top">
      1
   </td>
   <td align="right" valign="top">
      -1
   </td>
   <td align="right" valign="top">
      1
   </td>
</tr>
<tr>
   <td align="center" valign="top">
      7
   </td>
   <td align="right" valign="top">
      -1
   </td>
   <td align="right" valign="top">
      1
   </td>
   <td align="right" valign="top">
      1
   </td>
</tr>
<tr>
   <td align="center" valign="top">
      8
   </td>
   <td align="right" valign="top">
      1
   </td>
   <td align="right" valign="top">
      1
   </td>
   <td align="right" valign="top">
      1
   </td>
</tr>
</table>
</ul>
<!-- <img SRC="eqns/level2.gif" height=265 width=168> -->
The left-most column of Table 3.3, numbers 1 through 8, specifies a
(non-randomized) run order called the `Standard Order.'  These numbers
are also shown in Figure 3.1.  For example, run 1 is made at the
`low' setting of all three factors.
</td>
</tr>
<!-- end paragraph -->

<!-- begin paragraph -->
<tr>
<td width="15%" valign="top">
<i>
</i>
</td>
<td width="85%" valign="TOP">
<a name="Standard%20Order%20for%20a%202k%202%20Level%20Factorial"></a>
<b>Standard Order for a 2<sup><i>k</i></sup> Level Factorial Design</b>
</td>
</tr>
<!-- end paragraph -->

<!-- begin paragraph -->
<tr>
<td width="15%" valign="top">
<i>Rule for writing a 2<sup>k</sup> full factorial in
"standard order"</i>
</td>
<td width="85%" valign="TOP">
We can readily generalize the 2<sup>3</sup> standard order matrix to
a 2-level full factorial with <i>k</i> factors.  The first
(<i>X</i><sub>1</sub>) column starts with -1 and alternates in sign for
all 2<sup><i>k</i></sup> runs.  The second (<i>X</i><sub>2</sub>) column
starts with -1 repeated twice, then alternates with 2 in a row of the
opposite sign until all 2<sup><i>k</i></sup> places are filled.  The third
(<i>X</i><sub>3</sub>) column starts with -1 repeated 4 times, then 4
repeats of +1's and so on.  In general, the <i>i</i>-th column
(<i>X<sub>i</sub></i>) starts with 2<sup><i>i</i>-1</sup> repeats
of -1 folowed by 2<sup><i>i</i>-1</sup> repeats of +1.
</td>
</tr>
<!-- end paragraph -->

<!-- begin paragraph -->
<tr>
<td width="15%" valign="top">
<i>
</i>
</td>
<td width="85%" valign="TOP">
<b>Example of a 2<sup>3</sup> Experiment</b>
</td>
</tr>
<!-- end paragraph -->

<tr>
<td valign="TOP" width="15%">
<!-- Add marginal notes below -->
<i>Analysis matrix for the 3-factor complete factorial</i>
</td>

<td valign="TOP" width="85%">
<!-- Add main text below -->
An engineering experiment called for running three factors; namely,
Pressure (factor <i>X</i><sub>1</sub>), Table speed (factor
<i>X</i><sub>2</sub>) and Down force (factor <i>X</i><sub>3</sub>), each
at a `high' and `low' setting, on a production tool to determine which had
the greatest effect on product uniformity.  Two replications were run at
each setting.  A (full factorial) 2<sup>3</sup> design with 2 replications
calls for 8*2=16 runs.
<p>
</p>
<table noborder width="400">
<caption align="center">
   <b>TABLE 3.4 <a name="Model"></a>Model or Analysis Matrix
   for a 2<sup>3</sup> Experiment</b>
</caption>
<tr>
   <th align="center" valign="top" colspan="8">
      Model Matrix
   </th>
   <th align="center" valign="top" colspan="2">
      Response<br>
      Variables
   </th>
</tr>
<tr>
   <th width="%10" valign="bottom" align="center">
      <i>I</i>
   </th>
   <th width="%10" valign="bottom" align="center">
      <i>X</i><sub>1</sub>
   </th>
   <th width="%10" valign="bottom" align="center">
      <i>X</i><sub>2</sub>
   </th>
   <th width="%10" valign="bottom" align="center">
      <i>X</i><sub>1</sub>*<i>X</i><sub>2</sub>
   </th>
   <th width="%10" valign="bottom" align="center">
      <i>X</i><sub>3</sub>
   </th>
   <th width="%10" valign="bottom" align="center">
      <i>X</i><sub>1</sub>*<i>X</i><sub>3</sub>
   </th>
   <th width="%10" valign="bottom" align="center">
      <i>X</i><sub>2</sub>*<i>X</i><sub>3</sub>
   </th>
   <th width="%10" valign="bottom" align="center">
      <i>X</i><sub>1</sub>*<i>X</i><sub>2</sub>*<i>X</i><sub>3</sub>
   </th>
   <th width="%10" valign="bottom" align="center">
      Rep<br>
      1
   </th>
   <th width="%10" valign="bottom" align="center">
      Rep<br>
      2
   </th>
</tr>
<tr>
   <td colspan="10">
      <hr size="3">
    </td>
</tr>
<tr>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      -3
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
</tr>
<tr>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
       0
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
</tr>
<tr>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
       0
   </td>
</tr>
<tr>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      +2
   </td>
   <td width="10%" valign="top" align="center">
      +3
   </td>
</tr>
<tr>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
       0
   </td>
</tr>
<tr>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      +2
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
</tr>
<tr>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      -1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
</tr>
<tr>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +1
   </td>
   <td width="10%" valign="top" align="center">
      +6
   </td>
   <td width="10%" valign="top" align="center">
      +5
   </td>
</tr>
</table>
<p>
<!-- <img SRC="gifs/mat2by3a.gif" height=267 width=550> -->
The block with the 1's and -1's is called the <i>Model Matrix</i> or
the <i>Analysis Matrix. </i>The table formed by the columns
<i>X</i><sub>1</sub>, <i>X</i><sub>2</sub> and <i>X</i><sub>3</sub> is
called the <i>Design Table</i> or<i> Design Matrix.</i>
</p>
</td>
</tr>

<!-- begin paragraph -->
<tr>
<td width="15%" valign="top">
<i>
</i>
</td>
<td width="85%" valign="TOP">
<a name="Orthogonality%20Properties"></a><b>Orthogonality Properties of
Analysis Matrices for 2-Factor Experiments</b>
</td>
</tr>
<!-- end paragraph -->

<!-- begin paragraph -->
<tr>
<td width="15%" valign="top">
<i>
Eliminate correlation between estimates of main effects and interactions
</i>
</td>
<td width="85%" valign="TOP">
When all factors have been coded so that the high value is "1" and
the low value is "-1", the design matrix for any full (or suitably
chosen fractional) factorial experiment has columns that are all
pairwise <a href="https://www.itl.nist.gov/div898/handbook/pri/section7/pri7.htm#Orthogonality">orthogonal</a>
and all the columns (except the "I" column) sum to 0.
<p>
The orthogonality property is important because it eliminates
correlation between the estimates of the main effects and interactions.
</p>
</td>
</tr>
<!-- end paragraph -->








</table>

<img src="https://www.itl.nist.gov/div898/handbook/gifs/nvgbrbtm.gif" border="0" usemap="https://www.itl.nist.gov/div898/handbook/pri/section3/pri3331.htm#nvbar.nvbar">
<map name="nvbar.nvbar">
<area shape="rect" href="http://www.nist.gov" coords="22,6,67,20">
<area shape="rect" href="https://www.itl.nist.gov/div898/handbook" coords="3,23,92,40">
<area shape="rect" alt="Home" href="https://www.itl.nist.gov/div898/handbook/index.htm" coords="114,12,165,31">
<area shape="rect" alt="Tools &amp; Aids" href="https://www.itl.nist.gov/div898/handbook/toolaids.htm" coords="190,12,290,31">
<area shape="rect" alt="Search Handbook" href="https://www.itl.nist.gov/div898/handbook/search.htm" coords="318,14,376,30">
<area shape="rect" alt="Previous Page" href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri333.htm" coords="428,15,471,29">
<area shape="rect" alt="Next Page" href="https://www.itl.nist.gov/div898/handbook/pri/section3/pri3332.htm" coords="476,15,517,30">
<area shape="default" nohref>
</map>

</body>



```
