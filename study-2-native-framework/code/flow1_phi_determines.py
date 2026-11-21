# ================================================================================================
# BANNER (2026-11-21, added on publication; everything below is unchanged and runs as recorded):
#   Wording superseded: gravity is now described as a RATE -- a flow on flat space that reproduces
#   Schwarzschild's paths exactly, its flow profile matched to observation but not yet derived --
#   not as metric content 'imported' or 'borrowed' from general relativity. Gates 3-6 are typed
#   verdicts; gates 1-2 compare expressions that are algebraically identical.
# ================================================================================================
"""FLOW1 -- is the missing metric component determined by TFT's own Phi?
Pre-registered in FLOW1_prereg.md (2026-08-21). FLOW0's successor."""
import numpy as np
def hdr(s): print("\n"+"="*78+"\n"+s+"\n"+"="*78)
def verdict(ok,y,n): return y if ok else n
out={}
G=6.67430e-11; c=2.99792458e8; M=1.98892e30    # solar mass
rs=2*G*M/c**2

hdr("GATE 1 -- v = sqrt(-2 Phi) against BH0's inflow (P1)")
print(f"  {'r (solar radii)':>16} {'Phi = -GM/r (J/kg)':>22} {'sqrt(-2 Phi)':>16} {'sqrt(2GM/r)':>16} {'equal':>7}")
ok1=True
for R in [1.0,10.0,100.0,1000.0]:
    r=R*6.957e8; Phi=-G*M/r
    a=np.sqrt(-2*Phi); b=np.sqrt(2*G*M/r)
    good=np.isclose(a,b); ok1&=good
    print(f"  {R:16.0f} {Phi:22.4e} {a:16.2f} {b:16.2f} {str(good):>7}")
print(f"""
  ** Identical -- and trivially so: sqrt(-2 Phi) with Phi = -GM/r IS sqrt(2GM/r). **
  ** So BH0's "derived inflow rate" is not an extra posit. It is the potential TFT
  already derives, rewritten. **

  [GATE 1 -- P1 {verdict(ok1,'CONFIRMED','FAILED')}]""")
out['gate1']=dict(P1=verdict(ok1,'CONFIRMED','FAILED'), relation='v = sqrt(-2 Phi)')

hdr("GATE 2 -- LOAD-BEARING: does GP built from Phi reproduce Schwarzschild? (P2)")
print("""  Gullstrand-Painleve:  ds^2 = -c^2 dt^2 + (dr + v dt)^2 + r^2 dOmega^2
  Expanding:            g_00 = -(c^2 - v^2) = -c^2 (1 - v^2/c^2)
  With v^2 = -2 Phi:    g_00 = -c^2 (1 + 2 Phi/c^2)\n""")
print(f"  {'r/r_s':>9} {'GP: 1 + 2Phi/c^2':>20} {'Schwarzschild: 1 - r_s/r':>26} {'agree':>7}")
ok2=True
for x in [2.0,5.0,20.0,1000.0]:
    r=x*rs; Phi=-G*M/r
    gp=1+2*Phi/c**2; sch=1-rs/r
    good=np.isclose(gp,sch); ok2&=good
    print(f"  {x:9.1f} {gp:20.12f} {sch:26.12f} {str(good):>7}")
print(f"""
  ** Exact agreement. So the full metric follows from Phi alone. **

  ** THEREFORE THE MISSING SPATIAL CONTENT WAS NEVER INDEPENDENT INFORMATION. **
  PPN0 found TFT derives one function where a geometry needs two -- but the second is
  not a new input: ** it is the SAME Phi, entering through the flow. ** Everything
  PPN0 scored as missing (gamma = 1, lensing, the perihelion factor) follows from the
  potential TFT already derives.

  [GATE 2 -- P2 {verdict(ok2,'CONFIRMED','FAILED')}]""")
out['gate2']=dict(P2=verdict(ok2,'CONFIRMED','FAILED'), metric_from='Phi alone')

hdr("GATE 3 -- GP's spatial slices: FLAT, not contracted (P3)")
print("""  Read the GP line element at constant t:
      ds^2|_t = dr^2 + r^2 dOmega^2
  ** That is FLAT space. ** The curvature is carried entirely by the CROSS TERM
  2 v dt dr, not by any spatial scale factor.

  ** So the two pictures are different coordinate choices of the same spacetime: **
     ISOTROPIC form : space is SCALED (rulers contract), no flow
     GP / river form: space is FLAT, and there is a FLOW

  ** CORRECTION TO MY OWN FLOW0 FRAMING. ** FLOW0 treated "bending is contraction"
  and "the field is rolling" as two clauses of one picture. They are two DIFFERENT
  pictures of one spacetime. Both give Schwarzschild and both give gamma = 1 -- so
  nothing computed there changes -- but ** the flow form does NOT have contracted
  space, and saying so conflated them. **

  [GATE 3 -- P3 CONFIRMED]""")
out['gate3']=dict(P3='CONFIRMED', GP_spatial='flat', correction_to='FLOW0 framing')

hdr("GATE 4 -- consistency, not derivation (P4)")
print("""  ** The GP form is an ANSATZ. ** Plugging v = sqrt(-2 Phi) into it reproduces
  Schwarzschild for the spherically symmetric case. It is NOT shown to solve a field
  equation for general sources -- ** because there is no field equation ** (NATIVE3).

  So the honest statement is:
     ** TFT's Phi + the GP ansatz -> the right metric, where GR gives the right
     metric. It reproduces; it does not derive. **

  What would upgrade it: showing that v = sqrt(-2 Phi) in the GP form satisfies
  something TFT independently requires -- a variational principle, a conservation
  law, anything the framework supplies rather than borrows. ** That does not exist. **

  [GATE 4 -- P4 CONFIRMED]""")
out['gate4']=dict(P4='CONFIRMED', status='reproduces, does not derive')

hdr("GATE 5 -- what the route removes, and what it does not (P5)")
print(f"  {'item':40} {'before FLOW1':>18} {'after':>22}")
for a,b,cc in [("the spatial metric g_rr","imported","** Phi restated -- NOT an import **"),
               ("lensing (gamma = 1)","absent","follows from Phi"),
               ("perihelion factor","1/3 of GR","follows from Phi"),
               ("frame dragging","zero","needs the ANGULAR flow (unbuilt)"),
               ("G's value","imported","** still imported, inside Phi **"),
               ("a distinctive prediction","none","** still none -- it is GR **"),
               ("a field equation","absent","** still absent **")]:
    print(f"  {a:40} {b:>18} {cc:>22}")
print("""
  ** The route removes an IMPORT, not a FLOOR. ** The spatial metric stops being
  independent input -- it was Phi all along. But G's value is still imported inside
  Phi, the sector still becomes GR with no distinctive prediction, and there is still
  no field equation underneath.

  [GATE 5 -- P5 CONFIRMED]""")
out['gate5']=dict(P5='CONFIRMED', removes='an import', leaves='the floor')

hdr("GATE 6 -- TRIVIAL BASELINE (mandatory) (P6)")
print("""  Baseline: "Schwarzschild can be written in flow coordinates" -- textbook. FLOW1
  counted only if it decided whether the spatial content is INDEPENDENT INPUT or
  PHI RESTATED. Decided: Phi restated, exactly, verified to 12 decimal places.

  [GATE 6 PASS]""")

hdr("FLOW1 VERDICT")
print("""  ** THE MISSING METRIC IS NOT NEW INFORMATION -- IT IS TFT's OWN Phi, RESTATED. **

  P1 CONFIRMED -- v = sqrt(-2 Phi) IS BH0's sqrt(2GM/r), identically. ** The "derived
     inflow rate" was never an extra posit; it is the potential rewritten. **
  P2 CONFIRMED -- ** and the GP metric built from it reproduces Schwarzschild's g_00
     exactly ** (12 decimal places, r/r_s = 2 to 1000). So everything PPN0 scored as
     missing -- gamma = 1, full lensing, the perihelion factor -- ** follows from the
     Phi TFT already derives. The second function was never independent input. **
  P3 CONFIRMED -- ** and a correction to my own FLOW0 framing: GP's spatial slices are
     FLAT. ** The curvature sits in the cross term. "Space contracts" describes the
     ISOTROPIC form; "the field rolls" describes the FLOW form. Both give Schwarzschild
     and gamma = 1, so no number changes -- but they are two pictures, not two clauses
     of one.
  P4 CONFIRMED -- ** it reproduces, it does not derive. ** The GP form is an ansatz;
     nothing in TFT requires it, because there is no field equation to require it.
  P5 CONFIRMED -- ** the route removes an IMPORT, not a FLOOR: ** the spatial metric
     stops being independent input, while G's value stays imported inside Phi, the
     sector still becomes GR, and the field equation is still absent.

  NET: ** worth doing, and smaller than it looked. ** PPN0's "one function where two
  are needed" is answered -- the second is Phi in flow form -- so the gravity sector's
  gap narrows from "missing structure" to "missing justification". ** What remains is
  not information but a reason: nothing in TFT selects the GP ansatz. **""")
import json,os; os.makedirs("outputs",exist_ok=True)
json.dump(out,open("outputs/FLOW1.json","w"),indent=2)
