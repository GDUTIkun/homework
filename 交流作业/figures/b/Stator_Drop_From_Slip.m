function drop = stator_drop(e, f, speed, parameters)
e = e(:);
frequencyPu = f / parameters(6);
if frequencyPu <= 0
    drop = zeros(3,1);
    return
end
slip = 1 - speed / frequencyPu;
rs = parameters(1);
rr = parameters(3);
xls = frequencyPu * parameters(2);
xlr = frequencyPu * parameters(4);
xm = frequencyPu * parameters(5);
rotorTerm = complex(rr, slip * xlr);
parallelTerm = complex(rr, slip * (xlr + xm));
admittance = parallelTerm / (1i * xls * parallelTerm + 1i * xm * rotorTerm);
quadrature = [e(3)-e(2); e(1)-e(3); e(2)-e(1)] / sqrt(3);
drop = rs * (real(admittance) * e + imag(admittance) * quadrature);
end