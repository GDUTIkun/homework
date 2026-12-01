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
% Neglect magnetizing current. This form also gives zero current at zero slip.
admittance = slip / complex(rr, slip * (xls + xlr));
quadrature = [e(3)-e(2); e(1)-e(3); e(2)-e(1)] / sqrt(3);
drop = rs * (real(admittance) * e + imag(admittance) * quadrature);
end
