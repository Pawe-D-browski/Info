import importlib


_processors = importlib.import_module("info._processors.main")
name = _processors.name


def test_name() -> None:
    result = name(None, None)
    assert result is None

    result = name("", "AMD")
    assert result is None

    result = name("", "Intel")
    assert result is None

    result = name("   ", "AMD")
    assert result is None

    result = name("   ", "Intel")
    assert result is None

    result = name(None, "AMD")
    assert result is None

    result = name(None, "Intel")
    assert result is None

    result = name("AMD (TM) APU", "AMD")
    assert result is None

    result = name("Intel(R) CPU", "Intel")
    assert result is None

    result = name("64-Core Sample Test(TM) CPU @ 2.15 GHz", None)
    assert result == "64-Core Sample Test @ 2.15 GHz"

    result = name(" something(R) ", "unknown")
    assert result == "something"

    result = name("Intel(R) Core(TM) Ultra 5 135U", "VIA")
    assert result == "Intel Core Ultra 5 135U"

    result = name("AMD Ryzen Threadripper 2990WX 32-Core Processor", "VIA")
    assert result == "AMD Ryzen Threadripper 2990WX 32-Core"

    result = name("AMD Ryzen Threadripper 2990WX 32-Core Processor", "AMD")
    assert result == "Ryzen Threadripper 2990WX"

    result = name("AMD A6-9225 RADEON R4, 5 COMPUTE CORES 2C+3G", "AMD")
    assert result == "A6-9225"

    result = name("AMD 4700S 8-Core Processor Desktop Kit", "AMD")
    assert result == "4700S"

    result = name("AMD Ryzen Z1", "AMD")
    assert result == "Ryzen Z1"

    result = name("AMD Ryzen Z1 Extreme", "AMD")
    assert result == "Ryzen Z1 Extreme"

    result = name("AMD Ryzen 7 5800HS Creator Edition", "AMD")
    assert result == "Ryzen 7 5800HS Creator Edition"

    result = name("AMD Ryzen 7 5800HS with Radeon Graphics", "AMD")
    assert result == "Ryzen 7 5800HS"

    result = name("AMD EPYC 7543P 32-Core Processor ", "AMD")
    assert result == "EPYC 7543P"

    result = name("AMD EPYC 9754 128-Core Processor", "AMD")
    assert result == "EPYC 9754"

    result = name("AMD Athlon(tm) X4 860K Quad Core Processor", "AMD")
    assert result == "Athlon X4 860K"

    result = name("AMD Athlon 200GE with Radeon Vega Graphics", "AMD")
    assert result == "Athlon 200GE"

    result = name("AMD Ryzen 5 7540U w/ Radeon 740M Graphics", "AMD")
    assert result == "Ryzen 5 7540U"

    result = name("AMD Athlon(tm) II Dual-Core M340", "AMD")
    assert result == "Athlon II M340"

    result = name("	AMD Athlon(tm) 6500 Dual-Core Processor", "AMD")
    assert result == "Athlon 6500"

    result = name("AMD AMD Athlon(tm) 64 X2 Dual Core Processor 5200+", "AMD")
    assert result == "Athlon 64 X2 5200+"

    result = name("AMD Athlon(tm) X2 Dual Core Processor BE-2400", "AMD")
    assert result == "Athlon X2 BE-2400"

    result = name("Athlon 64 Dual Core 5600+", "AMD")
    assert result == "Athlon 64 5600+"

    result = name("AMD Ryzen 7 4850U Mobile Processor", "AMD")
    assert result == "Ryzen 7 4850U"

    result = name("AMD Mobile Athlon XP-M 2400+", "AMD")
    assert result == "Athlon XP-M 2400+"

    result = name("AMD Geode(tm) NX 2400+", "AMD")
    assert result == "Geode NX 2400+"

    result = name("AMD Turion(tm)X2 Ultra DualCore Mobile ZM-84", "AMD")
    assert result == "Turion X2 Ultra ZM-84"

    result = name("AMD Sempron(tm) 2650 APU with Radeon(tm) R3", "AMD")
    assert result == "Sempron 2650"

    result = name("AMD Opteron(tm) X3421 APU", "AMD")
    assert result == "Opteron X3421"

    result = name("AMD Embedded R-Series RX-421BD Radeon R7", "AMD")
    assert result == "Embedded R-Series RX-421BD"

    result = name("AMD FirePro(tm) A320 APU", "AMD")
    assert result == "FirePro A320"

    result = name("AMD A10 PRO-7800B R7, 12 Compute Cores 4C+8G", "AMD")
    assert result == "A10 PRO-7800B"

    result = name("AMD PRO A10-8770E R7, 10 COMPUTE CORES 4C+6G", "AMD")
    assert result == "PRO A10-8770E"

    result = name("AMD Ryzen 7 5800H with Radeon Graphics", "AMD")
    assert result == "Ryzen 7 5800H"

    result = name("AMD Ryzen 5 7600 6-Core Processor", "AMD")
    assert result == "Ryzen 5 7600"

    result = name("AMD Ryzen 9 5900HS Creator Edition", "AMD")
    assert result == "Ryzen 9 5900HS Creator Edition"

    result = name("AMD Ryzen 7 3800X 8-Core Processor", "AMD")
    assert result == "Ryzen 7 3800X"

    result = name("AMD Ryzen 9 5950X 16-Core Processor", "AMD")
    assert result == "Ryzen 9 5950X"

    result = name("AMD A10-8700P Radeon R6, 10 Compute Cores 4C + 6G", "AMD")
    assert result == "A10-8700P"

    result = name("AMD Ryzen 7 5800X3D 8-Core Processor", "AMD")
    assert result == "Ryzen 7 5800X3D"

    result = name("AMD Athlon 200GE with Radeon Vega Graphics ", "AMD")
    assert result == "Athlon 200GE"

    result = name("AMD Athlon Silver 3050U with Radeon Graphics", "AMD")
    assert result == "Athlon Silver 3050U"

    result = name("AMD Athlon(tm) II X2 210e Processor", "AMD")
    assert result == "Athlon II X2 210e"

    result = name("AMD Phenom(tm) II X3 720 Processor", "AMD")
    assert result == "Phenom II X3 720"

    result = name("AMD Ryzen Threadripper 1900X 8-Core Processor", "AMD")
    assert result == "Ryzen Threadripper 1900X"

    result = name("AMD Ryzen Threadripper PRO 5995WX 64-Cores", "AMD")
    assert result == "Ryzen Threadripper PRO 5995WX"

    result = name("AMD Ryzen 7 PRO 6850U with Radeon Graphics", "AMD")
    assert result == "Ryzen 7 PRO 6850U"

    result = name("AMD EPYC 7B13 64-Core Processor", "AMD")
    assert result == "EPYC 7B13"

    result = name("AMD A4-6300 APU with Radeon(tm) HD Graphics", "AMD")
    assert result == "A4-6300"

    result = name("AMD Phenom(tm) Ultra X4 14000 Processor", "AMD")
    assert result == "Phenom Ultra X4 14000"

    result = name("AMD FX(tm)-8350 Eight-Core Processor", "AMD")
    assert result == "FX-8350"

    result = name(" AMD Turion(tm) 64 X2 Mobile Technology TL-60", "AMD")
    assert result == "Turion 64 X2 TL-60"

    result = name("AMD Ryzen Embedded V2748 with Radeon Graphics", "AMD")
    assert result == "Ryzen Embedded V2748"

    result = name("AMD Opteron(tm) Processor 3280", "AMD")
    assert result == "Opteron 3280"

    result = name("AMD EPYC 7543P 32-Core Processor", "AMD")
    assert result == "EPYC 7543P"

    result = name("AMD A8-5600K APU with Radeon(tm) HD Graphics", "AMD")
    assert result == "A8-5600K"

    result = name("AMD A8-7650K Radeon R7E, 10 Compute Cores 4C+6G", "AMD")
    assert result == "A8-7650K"

    result = name("AMD A4 Micro-6400T APU + AMD Radeon R3 Graphics", "AMD")
    assert result == "A4 Micro-6400T"

    result = name("AMD GX-212JC SOC with Radeon(TM) R2E Graphics", "AMD")
    assert result == "GX-212JC"

    result = name("Quad-Core AMD Opteron(tm) Processor 2344 HE", "AMD")
    assert result == "Opteron 2344 HE"

    result = name("AMD Athlon(tm) 64 X2 Dual Core Processor 3800+", "AMD")
    assert result == "Athlon 64 X2 3800+"

    result = name("AMD EPYC 7R32 48-Core Processor", "AMD")
    assert result == "EPYC 7R32"

    result = name("Ryzen 7 4980U Microsoft Surface Edition", "AMD")
    assert result == "Ryzen 7 4980U"

    result = name("AMD A4 Micro-6400T APU + AMD Radeon R3 Graphics", "AMD")
    assert result == "A4 Micro-6400T"

    result = name("13th Gen Intel(R) Core(TM) i9-13900K", "Intel")
    assert result == "Core i9-13900K"

    result = name("Intel(R) Core(TM) i9-7900X CPU @ 3.30GHz", "Intel")
    assert result == "Core i9-7900X"

    result = name("11th Gen Intel(R) Core(TM) i7-11700K @ 3.60GHz", "Intel")
    assert result == "Core i7-11700K"

    result = name("Intel(R) Core(TM) i7-7700HQ CPU @ 2.80GHz", "Intel")
    assert result == "Core i7-7700HQ"

    result = name("Intel(R) Core(TM) i5-8500 CPU @ 3.00GHz", "Intel")
    assert result == "Core i5-8500"

    result = name("Intel(R) Core(TM) i3-350M CPU @ 2.30GHz", "Intel")
    assert result == "Core i3-350M"

    result = name("Intel(R) Core(TM) 7 150U", "Intel")
    assert result == "Core 7 150U"

    result = name("Intel(R) Core(TM) 5 120U", "Intel")
    assert result == "Core 5 120U"

    result = name("Intel(R) Core(TM) Core 3 100U", "Intel")
    assert result == "Core Core 3 100U"

    result = name("Intel(R) Core(TM) m7-6Y75 CPU @ 1.20GHz", "Intel")
    assert result == "Core m7-6Y75"

    result = name("Intel(R) Core(TM) m5-6Y57 CPU @ 1.10GHz", "Intel")
    assert result == "Core m5-6Y57"

    result = name("Intel(R) Core(TM) m3-7Y30 CPU @ 1.00GHz", "Intel")
    assert result == "Core m3-7Y30"

    result = name("Intel(R) Core(TM) i5 CPU M 520 @ 2.40GHz", "Intel")
    assert result == "Core i5 M 520"

    result = name("Intel(R) Core(TM) M-5Y71 CPU @ 1.20GHz", "Intel")
    assert result == "Core M-5Y71"

    result = name("Intel(R) Core(TM)2 Extreme CPU X9650 @ 3.00GHz", "Intel")
    assert result == "Core2 Extreme X9650"

    result = name("Intel(R) Core(TM)2 Quad CPU Q8400 @ 2.66GHz", "Intel")
    assert result == "Core2 Quad Q8400"

    result = name("Intel(R) Core(TM)2 Duo CPU E8435 @ 3.06GHz ", "Intel")
    assert result == "Core2 Duo E8435"

    result = name("Intel(R) Core(TM)2 Solo CPU U3500 @ 1.40GHz", "Intel")
    assert result == "Core2 Solo U3500"

    result = name("Intel(R) Core(TM) Duo CPU T2450 @ 2.00GHz", "Intel")
    assert result == "Core Duo T2450"

    result = name("Intel(R) Core(TM) Solo CPU T1400 @ 1.83GHz", "Intel")
    assert result == "Core Solo T1400"

    result = name("Intel(R) Celeron(R) M CPU 520 @ 1.60GHz", "Intel")
    assert result == "Celeron M 520"

    result = name("Celeron(R) Dual-Core CPU T3000 @ 1.80GHz", "Intel")
    assert result == "Celeron T3000"

    result = name("Intel(R) Celeron(R) D CPU 3.06GHz", "Intel")
    assert result == "Celeron D"

    result = name("Intel(R) Celeron(R) CPU G550T @ 2.20GHz", "Intel")
    assert result == "Celeron G550T"

    result = name("Intel(R) Celeron(R) CPU 877 @ 1.40GHz", "Intel")
    assert result == "Celeron 877"

    result = name("Intel(R) Atom(TM) CPU Z3735F @ 1.33GHz", "Intel")
    assert result == "Atom Z3735F"

    result = name("Intel(R) Atom(TM) x7-Z8750 CPU @ 1.60GHz", "Intel")
    assert result == "Atom x7-Z8750"

    result = name("Intel(R) Atom(TM) x5-Z8500 CPU @ 1.44GHz", "Intel")
    assert result == "Atom x5-Z8500"

    result = name("Intel Atom(R) x6413E Processor @ 1.50GHz", "Intel")
    assert result == "Atom x6413E"

    result = name("Intel(R) Atom(TM) CPU C2538 @ 2.40GHz", "Intel")
    assert result == "Atom C2538"

    result = name("Intel(R) Atom(TM) x7211E", "Intel")
    assert result == "Atom x7211E"

    result = name("Pentium(R) Dual-Core CPU T4300 @ 2.10GHz", "Intel")
    assert result == "Pentium T4300"

    result = name("Intel(R) Core(TM) Ultra 9 185H", "Intel")
    assert result == "Core Ultra 9 185H"

    result = name("Intel(R) Core(TM) Ultra 7 165U", "Intel")
    assert result == "Core Ultra 7 165U"

    result = name("Intel(R) Core(TM) Ultra 5 135U", "Intel")
    assert result == "Core Ultra 5 135U"

    result = name("Intel(R) Core(TM) Ultra 3 105UL", "Intel")
    assert result == "Core Ultra 3 105UL"

    result = name("Intel(R) Atom(TM) N450 CPU @ 1.66GHz", "Intel")
    assert result == "Atom N450"

    result = name("Intel® Atom™ D410 1.66 GHz", "Intel")
    assert result == "Atom D410"

    result = name("Intel(R) Atom(TM) Processor E3940 @ 1.60GHz", "Intel")
    assert result == "Atom E3940"

    result = name("Intel(R) Pentium(R) CPU G4560 @ 3.50GHz", "Intel")
    assert result == "Pentium G4560"

    result = name("Pentium(R) Dual-Core CPU E5800 @ 3.20GHz", "Intel")
    assert result == "Pentium E5800"

    result = name("Intel(R) Pentium(R) Gold G5500 CPU @ 3.80GHz", "Intel")
    assert result == "Pentium Gold G5500"

    result = name("Intel(R) Pentium(R) Silver J5040 CPU @ 2.00GHz", "Intel")
    assert result == "Pentium Silver J5040"

    result = name("Intel(R) Pentium(R) Silver N6005 @ 2.00GHz", "Intel")
    assert result == "Pentium Silver N6005"

    result = name("Intel(R) Pentium(R) D CPU 3.40GHz", "Intel")
    assert result == "Pentium D"

    result = name(" Intel(R) Pentium(TM) D 945 CPU @ 2.80GHz", "Intel")
    assert result == "Pentium D 945"

    result = name("Intel(R) Pentium(R) M processor 2.00GHz", "Intel")
    assert result == "Pentium M"

    result = name(" Intel(R) Pentium(R) 4 CPU 3.00GHz", "Intel")
    assert result == "Pentium 4"

    result = name("Intel(R) Pentium(R) III Mobile CPU 1200MHz", "Intel")
    assert result == "Pentium III"

    result = name("Intel(R) Xeon(R) Platinum 8110 @ 4.80GHz", "Intel")
    assert result == "Xeon Platinum 8110"

    result = name("Intel(R) Xeon(R) Platinum 8260 CPU @ 2.30GHz", "Intel")
    assert result == "Xeon Platinum 8260"

    result = name("Intel(R) Xeon(R) Platinum 8369HC B3 CPU", "Intel")
    assert result == "Xeon Platinum 8369HC B3"

    result = name("Intel(R) Xeon(R) Platinum 8260Y CPU @ 2.40GHz", "Intel")
    assert result == "Xeon Platinum 8260Y"

    result = name(" Intel(R) Xeon(R) W-2123 CPU @ 3.60GHz", "Intel")
    assert result == "Xeon W-2123"

    result = name("Intel(R) Xeon(R) Gold 5120T CPU @ 2.20GHz", "Intel")
    assert result == "Xeon Gold 5120T"

    result = name("Intel(R) Xeon(R) Silver 4210 CPU @ 2.20GHz", "Intel")
    assert result == "Xeon Silver 4210"

    result = name(" Intel(R) Xeon(R) Bronze 3206R CPU @ 1.90GHz", "Intel")
    assert result == "Xeon Bronze 3206R"

    result = name("Intel(R) Xeon(R) CPU Max 9480", "Intel")
    assert result == "Xeon Max 9480"

    result = name("Intel® Xeon® CPU Max 9468 Processor", "Intel")
    assert result == "Xeon Max 9468"

    result = name("Intel(R) Xeon Phi(TM) CPU 7210 @ 1.30GHz", "Intel")
    assert result == "Xeon Phi 7210"

    result = name("Intel(R) Xeon(R) Platinum P-8124 CPU @ 3.00GHz", "Intel")
    assert result == "Xeon Platinum P-8124"

    result = name("Intel(R) Xeon(R) CPU E5450 @ 3.00GHz", "Intel")
    assert result == "Xeon E5450"

    result = name("Intel(R) Xeon(R) MP 1.4 GHz", "Intel")
    assert result == "Xeon MP"

    result = name("Intel Xeon MP 3.66 GHz", "Intel")
    assert result == "Xeon MP"

    result = name("Intel(R) Xeon(R) w9-3495X", "Intel")
    assert result == "Xeon w9-3495X"

    result = name("Intel(R) Xeon(R) w7-2475X", "Intel")
    assert result == "Xeon w7-2475X"

    result = name("Intel(R) Xeon(R) w5-3423", "Intel")
    assert result == "Xeon w5-3423"

    result = name("Intel(R) Xeon(R) w3-2423 @ 3.60GHz", "Intel")
    assert result == "Xeon w3-2423"

    result = name("Intel(R) Xeon(R) W-2145 CPU @ 3.70GHz", "Intel")
    assert result == "Xeon W-2145"

    result = name("Intel(R) Xeon(R) W-10855M CPU @ 2.80GHz", "Intel")
    assert result == "Xeon W-10855M"

    result = name("Intel(R) Xeon(R) CPU D-1540 @ 2.00GHz", "Intel")
    assert result == "Xeon D-1540"

    result = name("Intel(R) Xeon(R) D-2187NT CPU @ 2.00GHz", "Intel")
    assert result == "Xeon D-2187NT"

    result = name("Intel(R) Xeon(R) CPU E7-4850 v4 @ 2.10GHz", "Intel")
    assert result == "Xeon E7-4850 v4"

    result = name("Intel(R) Xeon(R) CPU E7- 2870 @ 2.40GHz", "Intel")
    assert result == "Xeon E7-2870"

    result = name("Intel(R) Xeon(R) CPU E7- 8870 @ 2.40GHz", "Intel")
    assert result == "Xeon E7-8870"

    result = name("Intel(R) Xeon(R) CPU E5-1650 0 @ 3.20GHz", "Intel")
    assert result == "Xeon E5-1650"

    result = name("Intel(R) Xeon(R) CPU E5-2680 v4", "Intel")
    assert result == "Xeon E5-2680 v4"

    result = name("Intel(R) Xeon(R) CPU E3-1231 v3 @ 3.40GHz", "Intel")
    assert result == "Xeon E3-1231 v3"

    result = name("Intel(R) Xeon(R) CPU E3-1505M v5 @ 2.80GHz", "Intel")
    assert result == "Xeon E3-1505M v5"

    result = name("Intel(R) Xeon(R) CPU E31240 @ 3.30GHz", "Intel")
    assert result == "Xeon E3-1240"

    result = name("Intel(R) Xeon(R) CPU E31230 @ 3.20GHz", "Intel")
    assert result == "Xeon E3-1230"

    result = name("Intel(R) Xeon(R) E-2276M CPU @ 2.80GHz", "Intel")
    assert result == "Xeon E-2276M"

    result = name("Intel(R) Xeon(R) E-2136 CPU @ 3.30GHz", "Intel")
    assert result == "Xeon E-2136"

    result = name("Intel(R) Xeon(R) CPU X5650 @ 2.67GHz", "Intel")
    assert result == "Xeon X5650"

    result = name("Intel(R) Xeon(R) CPU W3530 @ 2.80GHz", "Intel")
    assert result == "Xeon W3530"

    result = name("Intel(R) Xeon(R) CPU E3110 @ 3.00GHz", "Intel")
    assert result == "Xeon E3110"

    result = name("Intel Itanium 2 9130M", "Intel")
    assert result == "Itanium 2 9130M"

    result = name("Itanium 2 1.6 GHz", "Intel")
    assert result == "Itanium 2"

    result = name("Intel Itanium 733 MHz", "Intel")
    assert result == "Itanium"

    result = name("Intel(R) Itanium 2 9760", "Intel")
    assert result == "Itanium 2 9760"

    result = name("Intel Quark D1000", "Intel")
    assert result == "Quark D1000"

    result = name("Intel(R) Quark(TM) X1021D", "Intel")
    assert result == "Quark X1021D"

    result = name("Intel(R) N97", "Intel")
    assert result == "N97"

    result = name("Intel(R) U303L", "Intel")
    assert result == "U303L"

    result = name("Intel(R) 300T", "Intel")
    assert result == "300T"
