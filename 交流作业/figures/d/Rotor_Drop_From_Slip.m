function drop = rotor_drop(er, f, speed, parameters)
er = er(:);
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
rotorCurrentPerEr = slip / rr;
rotorLeakageDropPerEr = 1i * xlr * rotorCurrentPerEr;
egPerEr = 1 + rotorLeakageDropPerEr;
statorCurrentPerEr = rotorCurrentPerEr + egPerEr / (1i * xm);
dropPerEr = rotorLeakageDropPerEr + complex(rs,xls) * statorCurrentPerEr;
quadrature = [er(3)-er(2); er(1)-er(3); er(2)-er(1)] / sqrt(3);
drop = real(dropPerEr) * er + imag(dropPerEr) * quadrature;
end