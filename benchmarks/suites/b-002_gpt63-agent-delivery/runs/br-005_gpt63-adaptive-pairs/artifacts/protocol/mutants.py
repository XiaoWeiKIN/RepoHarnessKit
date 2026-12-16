# Each change is independently applied to the pristine file.
MUTANTS = {
    "decimal": ("body.Sampling.Rate = rate", "body.Sampling.Rate = rate\n\tif rate == 0.1 { body.Sampling.Rate = 0.2 }"),
    "negzero": ("rate = 0\n", "// no normalization\n"),
    "one": ("body.Sampling.Rate = rate", "body.Sampling.Rate = rate\n\tif rate == 1 { body.Sampling.Rate = 0.5 }"),
    "hash": ("sha256.Sum256(data)", 'sha256.Sum256(append(data, 0))'),
    "zero": ("body.Sampling.Rate = rate", "body.Sampling.Rate = rate\n\tif rate == 0 { body.Sampling.Rate = 0.5 }"),
}
for name, value in dict(nan="rate != rate", pos="rate > 1e100", neg="rate < -1e100",
                        below="rate < 0 && rate > -1e-300", above="rate > 1 && rate < 1.000000000000001").items():
    MUTANTS[name] = ("if _, err := config.CompileJavaSampling(rate); err != nil {",
                     'if '+value+' { return "bad", "bad", nil }\n\tif _, err := config.CompileJavaSampling(rate); err != nil {')
MUTANTS["empty"] = ('return "", "", fmt.Errorf("%w: %v", ErrInvalid, err)', 'return "bad", "bad", fmt.Errorf("%w: %v", ErrInvalid, err)')
MUTANTS["sentinel"] = ('return "", "", fmt.Errorf("%w: %v", ErrInvalid, err)', 'return "", "", fmt.Errorf("rate: %v", err)')
